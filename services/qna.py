from db.collections import COLLECTIONS
from db.db import get_collection
from bson import ObjectId
from prompts.qna.register import get_qna_prompt

from core.retry import with_retry
from core.llm_client import llm_call
from core.config import TEMPERATURE_QNA
from core.token_utils import validate_context

async def build_context(doc_id, limit = 3):
     CHUNK_COLLECTION = get_collection(COLLECTIONS.get("CHUNKS","chunks"))
     doc_chunks = await CHUNK_COLLECTION.find({"doc_id" : ObjectId(doc_id)},{"_id":0,"text":1}).limit(limit).to_list() 
     doc_text = list(map(lambda doc: doc['text'] , doc_chunks))
     return "\n".join(doc_text)

@with_retry
async def ask_question(doc_id:str, question, prompt_version = 'v1'):
     context = await build_context(doc_id=doc_id)
     system_prompt = get_qna_prompt(prompt_version)
     print("="*30)
     prompt = f"""
        Question:{question}
        Context : {context}
    """
     
     validate_context(prompt=prompt)

     messages = [
          {"role":"system", "content":system_prompt},
          {"role":"user", "content":prompt}
     ]

     stream = llm_call(
          messages=messages,
          temperature=TEMPERATURE_QNA
     )

     print(stream)
     
     