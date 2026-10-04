import streamlit as st
import requests
import uuid


# --------------------------------------------------
# CONFIG
# --------------------------------------------------

API_URL = "http://127.0.0.1:8000"


# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="Personal Knowledge RAG",
    page_icon="🧠",
    layout="wide"
)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------
#if "conversations" not in st.session_state:
    #st.session_state.history_response=[]
    #history_response=requests.get(
       # f"{API_URL}/get_conversation")

    #if history_response.status_code == 200:
     #   st.session_state.conversation_history=(
      #      history_response.json().get("conversations",[])
      #  )
    #else:
       # st.session_state.conversation_history=[]

if "conversation_id" not in st.session_state:
    st.session_state.conversation_id = str(uuid.uuid4())

if "messages" not in st.session_state:
    st.session_state.messages = []

if "sources" not in st.session_state:
    st.session_state.sources = []


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("🧠 Personal Knowledge RAG")


# --------------------------------------------------
# NEW CHAT
# --------------------------------------------------

def new_chat():

    st.session_state.conversation_id = str(uuid.uuid4())
    st.session_state.messages = []
    st.session_state.sources = []
    


# --------------------------------------------------
# LAYOUT
# --------------------------------------------------

left, center, right = st.columns([1.1, 4, 1.5])


# ==================================================
# LEFT COLUMN
# ==================================================

with left:

    st.subheader("📄 Documents")

    uploaded_file = st.file_uploader(
        "Upload PDF",
        type=["pdf"]
    )

    if uploaded_file is not None:

        if st.button("Upload & Index", use_container_width=True):

            with st.spinner("Uploading and indexing..."):

                files = {
                    "file": (
                        uploaded_file.name,
                        uploaded_file.getvalue(),
                        "application/pdf"
                    )
                }

                try:

                    response = requests.post(
                        f"{API_URL}/upload",
                        files=files
                    )

                    if response.status_code == 200:

                        data = response.json()

                        st.success(
                            f"✓ {data['filename']} indexed"
                        )

                        st.write(
                            f"Chunks: {data['chunks']}"
                        )

                    else:

                        st.error(
                            f"Upload failed: {response.text}"
                        )

                except requests.exceptions.ConnectionError:

                    st.error(
                        "Could not connect to FastAPI."
                    )


    st.divider()
    if st.button(
            "＋ New Chat",
            use_container_width=True
        ):
            new_chat()

    st.subheader("💬 Chat History")
    #if st.session_state.conversation_history:
        #for conversation in st.session_state.conversation_history:
            #conversation_id=conversation["conversation_id"]
           # query=conversation["query"]
           # if st.button(
             #   query,
             #   key=f"conversation_{conversation_id}",
            #    use_container_width=True
            #):
                #st.session_state.conversation_id=conversation_id
                #st.rerun()
    #else:
        #st.info("No conversation yet")
    
        

    

     
    # Display current conversation
    if st.session_state.messages:

        st.write("Current conversation")

        for message in st.session_state.messages:

            if message["role"] == "user":

                if st.button(
                    message["content"][:30],
                    key=f"history_{id(message)}",
                    use_container_width=True
                ):
                    pass


# ==================================================
# CENTER COLUMN
# ==================================================

with center:

    st.subheader("Current Chat")

    # --------------------------------------------------
    # Initialize current QA
    # --------------------------------------------------

    if "current_question" not in st.session_state:
        st.session_state.current_question = None

    if "current_answer" not in st.session_state:
        st.session_state.current_answer = None


    # --------------------------------------------------
    # Chat input
    # --------------------------------------------------

    question = st.chat_input(
        "Ask something about your documents..."
    )


    # --------------------------------------------------
    # New question
    # --------------------------------------------------

    if question:

        # Replace the previous question
        st.session_state.current_question = question

        # Remove previous answer while processing
        st.session_state.current_answer = None

        # Clear previous sources
        st.session_state.sources = []


        # --------------------------------------------------
        # Request backend
        # --------------------------------------------------

        payload = {
            "conversation_id":
                st.session_state.conversation_id,

            "question": question
        }


        try:

            with st.spinner("Thinking..."):
                token = st.session_state["jwt_token"]
                print("token:"+token)
                header = {"Authorization":f"Bearer {token}"}
                response = requests.post(
                    f"{API_URL}/answer",
                    json=payload,
                    headers=header
                )


            if response.status_code == 200:

                data = response.json()
                print('recived answer from streamlit')
                answer = data["answer"]


                # Store ONLY the latest answer
                st.session_state.current_question=question
                st.session_state.current_answer = answer


                # Save sources
                st.session_state.sources = (
                    data.get("metadata_source", [])
                )

               # history_response=requests.get(
                    #f"{API_URL}/get_conversation"
                #)

                #if history_response.status_code==200:
                 #   st.session_state.conversation_history=(
                  #      history_response.json().get(
                  #          "conversations",
                  #          []
                   #     )
                   # )

            else:

                st.error(
                    f"Backend error: {response.text}"
                )


        except requests.exceptions.ConnectionError:

            st.error(
                "Could not connect to FastAPI."
            )


    # --------------------------------------------------
    # Display ONLY latest Q&A
    # --------------------------------------------------

    if st.session_state.current_question:

        with st.chat_message("user"):

            st.markdown(
                st.session_state.current_question
            )


    if st.session_state.current_answer:

        with st.chat_message("assistant"):

            st.markdown(
                st.session_state.current_answer
            )


# ==================================================
# RIGHT COLUMN
# ==================================================

with right:

    st.subheader("📚 Sources")

    if not st.session_state.sources:

        st.info(
            "Sources will appear here after "
            "you ask a question."
        )

    else:

        for index, source in enumerate(
            st.session_state.sources
        ):

            with st.container(border=True):

                st.markdown(
                    f"### 📄 {source.get('file_name', 'Unknown')}"
                )

                st.write(
                    f"**Page:** "
                    f"{source.get('page', 'N/A')}"
                )

  