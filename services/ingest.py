from datetime import datetime
from db.db import get_collection
from db.collections import COLLECTIONS
from core.token_utils import count_token
from core.config import MAX_INPUT_TOKEN



def chunk_text(text:str):
    words = text.split()
    current_tokens = []
    current_tokens_count = 0
    all_chunks = []
    for word in words:
        tokens = count_token(word)

        if (current_tokens_count + tokens) > MAX_INPUT_TOKEN:
            all_chunks.append(" ".join(current_tokens))
            current_tokens = [word]
            # print("CT: ",current_tokens_count + tokens)
            current_tokens_count = tokens
        else:
            current_tokens.append(word)
            current_tokens_count += tokens

    if current_tokens:
       all_chunks.append(" ".join(current_tokens))
    
    return all_chunks


async def ingest_document(title:str, text:str):
    DOC_COLLECTION = get_collection(COLLECTIONS.get("DOCUMENTS","documents"))
    CHUNK_COLLECTION = get_collection(COLLECTIONS.get("CHUNKS","chunks"))

    doc = {
        "title" : title,
        "created_at" : datetime.utcnow()
    }
    doc_id = await DOC_COLLECTION.insert_one(doc)

    chunks = chunk_text(text)
    chunk_docs = []
    for idx,chunk in enumerate(chunks):
        chunk_docs.append({
            "doc_id" : doc_id.inserted_id,
            "index" :  idx,
            "text" : chunk,
            "tokens" : count_token(chunk)
    })
    await CHUNK_COLLECTION.insert_many(chunk_docs)

    return doc_id.inserted_id


