import pandas as pd
import json
import streamlit as st
from google import genai
from google.genai import types

MODEL = "gemini-3.5-flash-lite"
client = genai.Client(api_key=st.secrets["API_KEY"])

st.write("Porawira Chokkhanchitchai (6840134222)")
st.write("for Basic Prog NLP")

example_json1 = "{'Word Class': 'PART OF SPEECH OF WORD, SUCH AS Noun, Adjective, Verb, Adverb', 'Definition': 'MEANING OF WORD', 'Example': 'THE WORD USED IN A SENTENCE, WITH THE WORD ITSELF SURROUNDED BY ASTERISKS LIKE *THIS*'}"
example_json2 = "{'Inflection': 'A DERIVED/INFLECTED FORM OF THE INPUT WORD', 'Word Class': 'WORD CLASS OF THE INFLECTED WORD, SUCH AS Noun, Adjective, Verb, Adverb', 'Definition': 'DEFINITION OF THE INFLECTED WORD'}"
example_json3 = "{'Root': 'A ROOT WORD OF THE INPUT WORD', 'Year': 'APPROXIMATE YEAR THE WORD WAS USED (GREGORIAN)', 'Origin': 'LANGUAGE WHICH THE WORD COMES FROM, SUCH AS LATIN, GREEK, ETC.', 'Definition': 'DEFINITION OF THE WORD DURING THE AFOREMENTIONED YEAR'}"

st.title("Welcome to EtymPlus!")
st.text("AI-Powered All-in-One Dictionary")
word = st.text_input(label="Enter an English word to get started.")
cleanword = word.lower().strip()

prompt1 = f"Return the word class(s), definition(s) and usage example(s) of the input word '{cleanword}' in JSON format, grouped by each definition. The keys for each category inside each definition are exactly 'Word class', 'Definition' and 'Example'. A single definition should look something like this: {example_json1}. If there are many definitions, please put them into lists sorted by the most common usage of the word."
prompt2 = f"Return derivational and inflectional variations of the input word '{cleanword}' in JSON format as well as its word class and meaning. Do not include the input word itself without any changes. The keys for each category should be exactly 'Inflection', 'Word Class' and 'Definition'. Here is an example: {example_json2} Try to organize the answers in lists while keeping words of the same word class close together in the rows."
prompt3 = f"Trace the etymological roots of the input word '{cleanword}' and return the root word(s), year(s), language(s) of origin and definition(s) (of the root word(s)) in JSON format. The keys for each category are exactly 'Root', 'Year', 'Origin' and 'Definition'. Here is an example: {example_json3}. If you have multiple answers, organize them in a list by year (descending) starting from the root word closest to present day usage."

prompt_list = [prompt1, prompt2, prompt3]

column1 = ["Word Class", "Definition", "Example"]
column2 = ["Inflection", "Word Class", "Definition"]
column3 = ["Root", "Year", "Origin", "Definition"]
column_list = [column1, column2, column3]

if " " in word:
    st.write("Error: Please only enter *one* word! (EtymPlus may not work as expected with compounds.)")

elif word != '':

    st.subheader(f"Looking up: '{cleanword.title()}'...")

    st.write("If you encounter a google.genai server error below, please wait a moment, then refresh the page to try again.")

    for prompt, columns in zip(prompt_list, column_list):
        response = client.models.generate_content(model=MODEL, contents=prompt, config=types.GenerateContentConfig(response_mime_type="application/json"))
        ans = json.loads(response.text)
        if isinstance(ans, dict):
            ans = [ans]
        df = pd.DataFrame(ans, columns=columns)
        df.index = range(1, len(df) + 1)

        if prompt != prompt1:
            st.dataframe(df.to_string(index=False))
        else:
            st.dataframe(df)

    funresp = client.models.generate_content(model=MODEL, contents=f"Return a fun fact related to the word '{cleanword}'.", config=types.GenerateContentConfig(response_mime_type="text/plain"))
    
    st.subheader("Did you know?")
    st.write(funresp)

