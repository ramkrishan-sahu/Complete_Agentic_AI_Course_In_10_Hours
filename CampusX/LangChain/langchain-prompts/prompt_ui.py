from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import streamlit as st
from langchain_core.prompts import PromptTemplate,load_prompt
import os 

load_dotenv()
# model = ChatOpenAI()


## model integration
os.environ["OPENROUTER_API_KEY"]=os.getenv("OPENROUTER_API_KEY")

from langchain.chat_models import init_chat_model
model=init_chat_model("openrouter:openrouter/free")

# ##model invoke
# response = model.invoke("Hello How are you?")
# response.content

st.header('Reasearch Tool')

paper_input = st.selectbox( "Select Research Paper Name", ["Attention Is All You Need", "BERT: Pre-training of Deep Bidirectional Transformers", "GPT-3: Language Models are Few-Shot Learners", "Diffusion Models Beat GANs on Image Synthesis"] )

style_input = st.selectbox( "Select Explanation Style", ["Beginner-Friendly", "Technical", "Code-Oriented", "Mathematical"] ) 

length_input = st.selectbox( "Select Explanation Length", ["Short (1-2 paragraphs)", "Medium (3-5 paragraphs)", "Long (detailed explanation)"] )

template = load_prompt('CampusX\Generative_AI_using_LangChain\LangChain\langchain-prompts\template.json')

if st.button('Summarize'):
    chain = template | model
    result = chain.invoke({
        'paper_input':paper_input,
        'style_input':style_input,
        'length_input':length_input
    })
    st.write(result.content)

#E:\DS_projects\github\Complete_Agentic_AI_Course_In_10_Hours\CampusX\Generative AI using LangChain\LangChain\langchain-prompts\prompt_ui.py


# CampusX\Generative_AI_using_LangChain\LangChain\langchain-prompts\prompt_ui.py