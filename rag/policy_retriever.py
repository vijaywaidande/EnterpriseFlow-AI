
from pathlib import Path
import chromadb


# Find the main project directory
BASE_DIR = Path(__file__).resolve().parents[1]

# Locate the policy documents folder
POLICY_DIR = BASE_DIR / "policies"

# Store the ChromaDB database locally
DB_DIR = BASE_DIR / "chroma_db"


# Create a persistent ChromaDB client
client = chromadb.PersistentClient(
    path=str(DB_DIR)
)

# Create or access our policy collection
collection = client.get_or_create_collection(
    name="company_policies"
)


def load_policy_documents():

    documents = []
    ids = []
    metadatas = []

    # Read every text file inside policies/
    for file_path in POLICY_DIR.glob("*.txt"):

        content = file_path.read_text(
            encoding="utf-8"
        )

        # Split policy into individual non-empty lines
        chunks = [
            line.strip()
            for line in content.splitlines()
            if line.strip()
        ]

        for index, chunk in enumerate(chunks):

            documents.append(chunk)

            ids.append(
                f"{file_path.stem}_{index}"
            )

            metadatas.append({
                "source": file_path.name
            })

    return documents, ids, metadatas


def index_policies():

    documents, ids, metadatas = load_policy_documents()

    if not documents:
        raise ValueError(
            "No policy documents found in the policies folder."
        )

    # Store or update policy chunks in ChromaDB
    collection.upsert(
        documents=documents,
        ids=ids,
        metadatas=metadatas
    )

    return len(documents)


def retrieve_policies(query: str, top_k: int = 3):

    # Index documents if the database is empty
    if collection.count() == 0:
        index_policies()

    # Search for semantically relevant policy chunks
    results = collection.query(
        query_texts=[query],
        n_results=min(top_k, collection.count())
    )

    return results["documents"][0]


if __name__ == "__main__":

    total = index_policies()

    print(f"Indexed {total} policy chunks.")

    question = (
        "What approval is needed before accessing company software?"
    )

    retrieved = retrieve_policies(question)

    print("\nRelevant policy information:")

    for document in retrieved:
        print("-", document)
