
import streamlit as st
import requests
st.set_page_config(
    page_title="Login",
    page_icon="🔐",
    layout="centered"
)

# ---------------- SESSION STATE ----------------

if "users" not in st.session_state:
    st.session_state.users = {}

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "page" not in st.session_state:
    st.session_state.page = "login"

if "jwt_token" not in st.session_state:
    st.session_state["jwt_token"]=None
# =================================================
# LOGIN PAGE
# =================================================

if st.session_state.page == "login":

    st.title("🔐 Login")

    username = st.text_input("Username")

    password = st.text_input(
        "Password",
        type="password"
    )

    if st.button("Login", use_container_width=True):

        
        if not username or not password:
            st.warning("Please enter both username and password.")
        else:
            try:
                response = requests.post(
                "http://localhost:8000/login",
                
                    json ={
                        "username":username,
                        "password":password
                    }
                
                )
            except requests.exceptions.RequestException:
                st.error("Cannot reach the server. Is FastAPI running?")
            if response.status_code == 200:
                st.session_state.logged_in = True
                st.session_state.username = username
                st.session_state.jwt_token = response.json()["access_token"]
                st.switch_page("pages/dashboard.py")
            elif response.status_code == 401:
                st.error("Incorrect username or password.")
            else:
                st.error(f"Login failed ({response.status_code}).")

    st.write("")

    st.write("Don't have an account?")

    if st.button("Register", use_container_width=True):
        st.session_state.page = "register"
        st.rerun()


# =================================================
# REGISTRATION PAGE
# =================================================

elif st.session_state.page == "register":

    st.title("📝 Register")

    new_username = st.text_input(
        "Username",
        key="register_username"
    )

    new_email = st.text_input(
        "Email",
        key="register_email"
    )

    new_password = st.text_input(
        "Password",
        type="password",
        key="register_password"
    )

    department = st.selectbox(
        "Department",
        ["Finance", "IT", "HR"],
        key="register_department"
    )

    if st.button("Register", use_container_width=True):

        if not new_username or not new_email or not new_password:
            st.warning("Please fill in all fields.")

        elif new_username in st.session_state.users:
            st.error("Username already exists.")

        else:
            # Save user
            st.session_state.users[new_username] = {
                "email": new_email,
                "password": new_password,
                "department": department
            }

            st.success("Registration successful!")

            # Go back to Login
            st.session_state.page = "login"

            st.rerun()

    st.write("")

   

