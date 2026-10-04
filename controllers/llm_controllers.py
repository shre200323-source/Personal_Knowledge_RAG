from services.llm_service import LLMService

llm_obj=LLMService()
def Inject_to_LLM(question,answer):
    return llm_obj.generate_answer(question=question,context=answer)
