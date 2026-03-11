import streamlit as st
import os
from openai import OpenAI
from pydantic import BaseModel, Field
from typing import List
import requests

st.set_page_config(page_title="AI Agent SDK Explorer", page_icon="🤖", layout = "wide")
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY") # Set your OpenAI API key here or in your environment variables
client = OpenAI()

#models
class Recipe(BaseModel):
    title: str
    ingredients: List[str]
    cooking_time: str
    instructions: List[str]





def recipe_generator(dish_name: str):

    prompt = f"""
    Generate a detailed recipe for {dish_name}. 
    return JSON with:
    title,
    ingredients (list),
    cooking_time,
    instructions (list).
    """

    response = client.chat.completions.create(
        model = "gpt-3.5-turbo",
        messages = [{"role":"user", "content": prompt}],
        response_format = {"type": "json_object"}
    )

    recipe_json = response.choices[0].message.content

    recipe = Recipe.model_validate_json(recipe_json)


    return recipe



def web_research_agent(query: str):

    url = "https://api.duckduckgo.com/"
    params = {
        "q" : query,
        "format" : "json"
    }

    response = requests.get(url, params = params)
    data = response.json()

    abstract = data.get("Abstract", "No Detailed info found")

    return abstract


# -------- UI Layout --------
st.title("🤖 AI Agent Explorer")
st.markdown("Explore the capabilities of your AI agents.")

# Sidebar for API Key
with st.sidebar:
    st.header("Settings")
    api_key = st.text_input("OpenAI API Key", type="password", value=os.getenv("OPENAI_API_KEY", ""))
    if not api_key:
        st.warning("Please enter your OpenAI API key to use AI agents.")

# Main Tabs
tab1, tab2 = st.tabs(["🍳 Recipe Generator", "🔍 Web Research"])

with tab1:
    st.header("Recipe Generator")
    dish = st.text_input("What would you like to cook?", placeholder="e.g. Pasta Carbonara")
    if st.button("Generate Recipe"):
        if not api_key:
            st.error("API Key missing!")
        else:
            try:
                client = OpenAI(api_key=api_key)
                with st.spinner("Chef AI is thinking..."):
                    recipe = recipe_generator(dish)
                    st.success(f"Recipe for {recipe.title} ready!")
                    
                    col1, col2 = st.columns(2)
                    with col1:
                        st.subheader("Ingredients")
                        for ing in recipe.ingredients:
                            st.write(f"- {ing}")
                    with col2:
                        st.subheader("Details")
                        st.write(f"**Cooking Time:** {recipe.cooking_time}")
                        
                    st.subheader("Instructions")
                    for i, step in enumerate(recipe.instructions):
                        st.write(f"{i+1}. {step}")
            except Exception as e:
                st.error(f"Error generating recipe: {e}")

with tab2:
    st.header("Web Research")
    query = st.text_input("What do you want to research?", placeholder="e.g. Artificial Intelligence")
    if st.button("Research"):
        with st.spinner("Researching..."):
            result = web_research_agent(query)
            st.info(result)