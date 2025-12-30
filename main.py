from services import ingest, qna
from db.db import connect_db
from asyncio import run

doc = ''
FILE_PATH = "source/"

with open(f'{FILE_PATH}/angular.txt', 'r') as f:
    doc = f.read()


async def main():
    try:
        await connect_db()
        # doc_id = await ingest.ingest_document(title="Angular intro", text = doc)
        question = input("Enter your question: ")
        res = await qna.ask_question(doc_id="69537b7801fa6fa9eb2a42fa",question=question) 
    except Exception as e:
        print(e)


if __name__ == "__main__":
    run(main=main())