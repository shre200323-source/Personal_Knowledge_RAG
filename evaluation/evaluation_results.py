import asyncio

from services.chromadb import ChromaDBService
from .evaluation_dataset import dataset


class Evaluation:

    def __init__(self):
        self.chromadb_service = ChromaDBService()

    async def recall_at_k(self, question, top_k):

        # -----------------------------------------
        # 1. Find the question in evaluation dataset
        # -----------------------------------------
        evaluation_item = None

        for item in dataset:

            if item.get("Question") == question:
                evaluation_item = item
                break

        # Question not found
        if evaluation_item is None:
            raise ValueError(
                f"Question not found: {question}"
            )

        # -----------------------------------------
        # 2. Get ground-truth relevant chunk IDs
        # -----------------------------------------
        relevant_ids = evaluation_item.get(
            "CHUNK_INDEX",
            []
        )

        if not relevant_ids:
            raise ValueError(
                f"No relevant chunk IDs found for: {question}"
            )

        # -----------------------------------------
        # 3. Retrieve top-K documents from Chroma
        # -----------------------------------------
        chroma_results = await self.chromadb_service.search_documents(
                    query=question,
                    k=10
                )

        # -----------------------------------------
        # 4. Extract chunk IDs from retrieved docs
        # -----------------------------------------
        retriever_ids=[]
        for doc in chroma_results:
            retriever_ids.append(doc.metadata.get("CHUNK_ID"))
            

        # Remove None values
        retriever_ids = [
            chunk_id
            for chunk_id in retriever_ids
            if chunk_id is not None
        ]

        # -----------------------------------------
        # 5. Calculate number of relevant chunks
        #    retrieved in top-K
        # -----------------------------------------
        hits = 0
        rank_of_first_relevant_result=0
        for relevant_id in relevant_ids:

            if relevant_id in retriever_ids:
                hits += 1
            else:
                rank_of_first_relevant_result+=1

        # -----------------------------------------
        # 6. Recall@K
        # -----------------------------------------
        recall_value = hits / len(relevant_ids)
        precision_k_value=hits/top_k

        # -----------------------------------------
        # 7. Print evaluation information
        # -----------------------------------------
        print("\n" + "=" * 60)

        print("QUESTION:")
        print(question)

        print("\nGROUND TRUTH CHUNK IDs:")
        print(relevant_ids)

        print("\nRETRIEVED CHUNK IDs:")
        print(retriever_ids)

        print("\nHITS:")
        print(hits)

        print("\nTOTAL RELEVANT CHUNKS:")
        print(len(relevant_ids))

        print(f"\nRECALL@{top_k}:")
        print(recall_value)

        print(f"\nPrecision@{top_k}:")
        print(precision_k_value)

        print(f"\nReciprocal_rank")
        print(rank_of_first_relevant_result+1)
        


        print("=" * 60)

        return recall_value


# -------------------------------------------------
# Run evaluation
# -------------------------------------------------

async def main():

    eva = Evaluation()

    question = "I faced Discrimination? What to do?"

    recall = await eva.recall_at_k(
        question=question,
        top_k=3
    )

    print(f"\nFinal Recall@3 = {recall}")


if __name__ == "__main__":

    asyncio.run(main())