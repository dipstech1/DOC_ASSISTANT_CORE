from db.collections import COLLECTIONS
from db.db import get_collection
from bson import ObjectId
from prompts.qna.register import get_qna_prompt

from core.retry import with_retry
from core.llm_client import llm_call
from core.config import TEMPERATURE_QNA, GEMINI_INPUT_PROMPT_COST, GEMINI_OUTPUT_PROMPT_COST
from core.token_utils import validate_context
from core.prompt_cost import calculate_cost

async def build_context(doc_id, limit = 3):
     CHUNK_COLLECTION = get_collection(COLLECTIONS.get("CHUNKS","chunks"))
     doc_chunks = await CHUNK_COLLECTION.find({"doc_id" : ObjectId(doc_id)},{"_id":0,"text":1}).limit(limit).to_list() 
     doc_text = list(map(lambda doc: doc['text'] , doc_chunks))
     return "\n".join(doc_text)

async def update_prompt_cost(doc_id,  llm_response):
     PROMPT_COLLECTION = get_collection(COLLECTIONS.get("PROMPTS","prompts"))
     res = await PROMPT_COLLECTION.update_one(
          {"doc_id": ObjectId(doc_id)}, 
          {               "$push" : {
                    "details" : llm_response
               }
          }, 
          upsert=True
     )
     return res.raw_result

async def is_question_already_asked(doc_id, question:str):
      PROMPT_COLLECTION = get_collection(COLLECTIONS.get("PROMPTS","prompts"))
      question_asked = await PROMPT_COLLECTION.find({"doc_id" : ObjectId(doc_id), "details.question" : question.lower()}).to_list()
      if len(question_asked) > 0 :
           return question_asked[0]['details']
      else:
           return None
           



@with_retry
async def ask_question(doc_id:str, question, prompt_version = 'v1'):

     is_same_question = await is_question_already_asked(doc_id=doc_id,question=question)

     if not is_same_question:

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

          usage = stream.usage # type: ignore

          details = {
               "input_tokens" : usage.prompt_tokens, # type: ignore
               "total_tokens" : usage.total_tokens, # type: ignore
               "answer" : stream.choices[0].message.content, # type: ignore
               "question" : question,
               "prompt_cost" : calculate_cost(input_token=usage.prompt_tokens,output_token=usage.total_tokens, input_price=GEMINI_INPUT_PROMPT_COST, output_price=GEMINI_OUTPUT_PROMPT_COST), # type: ignore
          }
          res = await update_prompt_cost(doc_id,details)

          print(stream)
     else:
          print("Fetching from previously asked: ", is_same_question)
     
     