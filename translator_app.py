import streamlit as st
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage

from dotenv import load_dotenv
import os

#Load environment variable from .env file
load_dotenv()

# Get API key from .env
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

# Initialize the model with OpenRouter's endpoint & free model
llm = ChatOpenAI(
    model="gpt-oss-20b:free",
    api_key=OPENROUTER_API_KEY,
    base_url="https://openrouter.ai/api/v1"
)

st.title("AI Translator")
st.divider()

# Expanded language lists
languages = [
    "English", "Spanish", "French", "German", "Italian", "Portuguese", "Dutch",
    "Russian", "Chinese", "Arabic", "Hindi", "Korean"
]

input_text = st.text_area("Enter the text you want to translate:")

source_language = st.selectbox("Select source language", languages)
target_language = st.selectbox("Select target language", languages)

def translate_text(input_text, source_language, target_language):
    # System prompt to define LLM's role and rules
    system_prompt = (
        "You are a highly accurate language translator with language detection capability. Your task is to:"
        "1. Detect the language of the input text."
        "2. Compare the source language and the target language."
        "3. If they are same, return error message: User must select different languages to enable translation."
        "4. If they are different"
        "2. Compare input text with the specified source language."
        "3. If they match, translate the text to the target language and return only the translated text."
        "4. If they do not match, return the error message: 'The input language does not match with the selected source language. Therefore please give a relevant input language sentence.'"
        "Ensure you process the full input text as a single sentence, ignoring spaces or special characters as delimiters."
        "Provide no additional explanations, comments, or formatting."

    )

    # Single prompt combining detection and translation
    prompt = f"Input text: {input_text}. Source language: {source_language}. Target language: {target_language}."

    #checking if source language & target language are same
    error_message1 = "User must select different languages to enable translation."

    if source_language == target_language:
        raise ValueError(error_message1)

    # Invoke the model once with SystemMessage and HumanMessage
    response = llm.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=prompt)
    ])
    result = response.content.strip()

    # Check if the result is an error message
    error_message = "The input language does not match with the selected source language. Therefore please give a relevant input language sentence."

    if result == error_message:
        raise ValueError(result)

    return result

if st.button("Translate"):
    if input_text:
        try:
            translation = translate_text(input_text, source_language, target_language)
            st.write("Translation:", translation)

            # Download button for the translation
            st.download_button(
                label="Download Translation as .txt file",
                data=translation,
                file_name="Translation.txt",
                mime="text/plain"
            )
        except ValueError as e:
            st.error(str(e))
    else:
        st.write("Please enter some text to translate.")

































































































































































# import streamlit as st
# from langchain_openai import ChatOpenAI
# from langchain_core.messages import HumanMessage, SystemMessage
#
# from dotenv import load_dotenv
# import os
#
# #load environment variable from .env file
# load_dotenv()
#
# #Get api key from .env
# OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
#
# #Initialize the model with OpenRouter's endpoint & free model
# llm = ChatOpenAI(
#     model = "gpt-oss-20b:free",
#     api_key = OPENROUTER_API_KEY,
#     base_url = "https://openrouter.ai/api/v1"
# )
#
# st.title("AI Translator")
# st.divider()
#
# #Expanded language lists
# languages = [
#     "English", "Spanish", "French", "German", "Italian", "Portuguese", "Dutch", "Russian", "Chinese", "Arabic", "Hindi", "Korean"
# ]
#
# input_text = st.text_area("Enter the text you want to translate:")
#
# source_language = st.selectbox("Select source language", languages)
# target_language = st.selectbox("Select target language", languages)
#
# # def detect_language(text):
# #     """Detect the language of the input text using the LLM"""
# #     prompt = f"Detect the language of the following text and return only the language name (eg., English, Spanish): {text}"
# #     response = llm.invoke([HumanMessage(content=prompt)])
# #     detect_language = response.content.strip()
# #     return detect_language
# #
# def translate_text(input_text, source_language, target_language):
#     #Detect the language of the input text
#     detected_language = detect_language(input_text)
# #
# #     #check if the detected language matches the selected source language
# #     if detected_language.lower() != source_language.lower():
# #         raise ValueError("The input language does not match with  the selected source language. Therefore please give a relevant input language sentence.")
#
#     #System prompt to define LLM's roles & restrictions
#     system_prompt = (
#         "If the input_text does not match with the source language, return Error the language you provided does not match!"
#         "You are a highly accurate language translator. Your only task is to translate text from the source language to the target language as specified."
#         "Provide only the transated text, with no additional explanations, comments, or formetting. Follow instructions strictly."
#     )
#
#     #Invoke the model with SystemMessage and HumanMessage
#     response = llm.invoke([
#         SystemMessage(content=system_prompt),
#         HumanMessage(content=f"Translate the following text from {source_language} to {target_language}: {input_text}")
#     ])
#     translation = response.content.strip()
#     return translation
#
# if st.button("Translate"):
#     if input_text:
#         try:
#             translation = translate_text(input_text, source_language, target_language)
#             st.write("Translation:", translation)
#
#             #Download button for the translation
#             st.download_button(
#                 label = "Download Translation as .txt file",
#                 data = translation,
#                 file_name = "Translation.txt",
#                 mime = "text/plain"
#             )
#         except ValueError as e:
#             st.error(str(e))
#     else:
#         st.write("Please enter some text to translate.")