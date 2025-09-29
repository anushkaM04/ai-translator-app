from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage

from dotenv import load_dotenv
import os

#load environment variable from .env file
load_dotenv()

#Get api key from .env
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

#Initialize the model with OpenRouter's endpoint & free model
llm = ChatOpenAI(
    model = "gpt-oss-20b:free",
    api_key = OPENROUTER_API_KEY,
    base_url = "https://openrouter.ai/api/v1"
)

# result = llm.invoke("hello")
#
# print(result.content)


#Expanded language lists
languages = [
    "English", "Spanish", "French", "German", "Italian", "Portuguese", "Dutch", "Russian", "Chinese", "Arabic", "Hindi", "Korean"
]

input_text = str(input("Now enter your text: "))

def translate_text(input_text):
    prompt = f"Translate the following text from English to Hindi. Provide only the translated text, nothing else: {input_text}"
    response = llm.invoke(prompt)
    return response.content

result = translate_text(input_text)
print(result)