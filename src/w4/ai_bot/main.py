import os
from dotenv import load_dotenv

# Authentication
from azure.core.credentials import AzureKeyCredential

# Azure AI Search
from azure.search.documents import SearchClient

# Azure OpenAI
from openai import AzureOpenAI

# -------------------------------------------------------------------------
# SETUP
# -------------------------------------------------------------------------

load_dotenv('../../.env')

# Storage Config
STORAGE_ACCOUNT_URL = os.getenv("AZURE_STORAGE_ACCOUNT_URL")
CONTAINER_NAME = os.getenv("BLOB_CONTAINER_NAME")

# Search Config
SEARCH_ENDPOINT = os.getenv("AZURE_SEARCH_ENDPOINT")
SEARCH_INDEX_NAME = os.getenv("AZURE_SEARCH_INDEX_NAME")
SEARCH_API_KEY = os.getenv("AZURE_SEARCH_API_KEY")

# OpenAI Config
OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
OPENAI_API_KEY = os.getenv("AZURE_OPENAI_API_KEY")
OPENAI_DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
OPENAI_API_VERSION = os.getenv("AZURE_OPENAI_API_VERSION")


# -------------------------------------------------------------------------
# CORE FUNCTIONS
# -------------------------------------------------------------------------

def search_documents(username: str, query: str, top_k: int = 3):
    """
    Searches Azure AI Search using SERVER-SIDE FILTERING.
    Since 'metadata_storage_path' is now Filterable, we let Azure do the work.
    """
    try:
        print(f"--- Searching index '{SEARCH_INDEX_NAME}' for: '{query}' ---")

        search_client = SearchClient(
            endpoint=SEARCH_ENDPOINT,
            index_name=SEARCH_INDEX_NAME,
            credential=AzureKeyCredential(SEARCH_API_KEY)
        )

        # ---------------------------------------------------------
        # SERVER-SIDE FILTER LOGIC
        # ---------------------------------------------------------
        # 1. Define the user's folder URL
        user_folder_url_prefix = f"{STORAGE_ACCOUNT_URL}/{CONTAINER_NAME}/{username}/"

        # 2. Define the "End" of that folder range using the tilde character '~'
        # This covers all possible files inside that folder.
        upper_bound = user_folder_url_prefix + "~"

        # 3. Create the OData Filter Expression
        # logic: path >= '.../vijeth/' AND path < '.../vijeth/~'
        filter_expression = (
            f"metadata_storage_path ge '{user_folder_url_prefix}' and "
            f"metadata_storage_path lt '{upper_bound}'"
        )

        print(f"Applying Server Filter: {filter_expression}")

        # 4. Execute Search
        # Notice we removed the python loop. We trust Azure to return only valid docs.
        results = search_client.search(
            search_text=query,
            filter=filter_expression,  # <--- The Magic Happens Here
            select=["content", "metadata_storage_path"],
            top=top_k
        )

        documents = []
        for result in results:
            documents.append({
                "content": result.get("content"),
                "source": result.get("metadata_storage_path")
            })

        print(f"Found {len(documents)} relevant documents for user '{username}'.")
        return documents

    except Exception as e:
        print(f"ERROR: Search failed. Details: {e}")
        return []


def generate_rag_answer(user_question: str, context_docs: list):
    """
    Generates answer using Azure OpenAI.
    """
    try:
        print("--- Generating answer with Azure OpenAI... ---")

        if not context_docs:
            return "No relevant documents found. (Note: Ensure the Indexer has run and processed your file)."

        # Prepare Context
        context_text = "\n\n".join([f"Source: {doc['source']}\nContent: {doc['content']}" for doc in context_docs])

        client = AzureOpenAI(
            azure_endpoint=OPENAI_ENDPOINT,
            api_key=OPENAI_API_KEY,
            api_version=OPENAI_API_VERSION
        )

        system_prompt = """You are a helpful assistant. 
        Answer the user's question using ONLY the provided context. 
        If the answer is not in the context, say you don't know."""

        response = client.chat.completions.create(
            model=OPENAI_DEPLOYMENT,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Context:\n{context_text}\n\nQuestion: {user_question}"}
            ],
            temperature=0.7
        )

        return response.choices[0].message.content

    except Exception as e:
        print(f"ERROR: OpenAI generation failed. Details: {e}")
        return "Error generating answer."


# -------------------------------------------------------------------------
# MAIN
# -------------------------------------------------------------------------

def main():
    print("===== Azure RAG Document Chatbot =====")
    print("Ask your questions (type 'exit' to quit)\n")

    current_username = "Prajwal"  # fixed user folder

    while True:
        try:
            user_query = input("Question: ").strip()

            # Exit condition
            if user_query.lower() == "exit":
                print("\nExiting the chatbot. Goodbye! 👋")
                break

            if not user_query:
                continue

            # Search documents
            context_docs = search_documents(current_username, user_query)

            # Generate answer
            final_answer = generate_rag_answer(user_query, context_docs)

            # Output
            print("\nANSWER:")
            print(final_answer)
            print("-" * 50)

        except KeyboardInterrupt:
            print("\n\nChatbot stopped by user.")
            break



if __name__ == "__main__":
    main()