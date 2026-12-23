from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough


model = init_chat_model("ollama:qwen2.5-coder:7b")

# first chain

review_prompt = ChatPromptTemplate.from_template("""
You are a senior Python developer.

Review the following Python code.
Identify logical bugs and explain them briefly.
Do not provide corrected code yet.

Code:
{code}
""")

review_chain = review_prompt | model | StrOutputParser()


# second chain

fix_prompt = ChatPromptTemplate.from_template("""
Fix the following Python code based on the review.

Original code:
{code}

Code review:
{review}

Return only the corrected Python code.
""")

fix_chain = fix_prompt | model | StrOutputParser()

workflow = (
    RunnablePassthrough.assign(review=review_chain) | RunnablePassthrough.assign(fixed_code=fix_chain)
)


code = """
def first_even(numbers):
    for n in numbers:
        if n % 2 == 0:
            return n
        return None
"""

result = workflow.invoke({"code": code})

print("Code Review:")
print(result["review"])

print("Corrected Code:")
print(result["fixed_code"])