import streamlit as st
import openai
import os
from dotenv import load_dotenv
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

st.set_page_config(page_title="Title Generator")

st.title("Title Generator ")
st.write("Enter your project idea and get a catchy title for it!")

idea = st.text_input("Describe your project idea",
                     placeholder="e.g., A website that connects local farmers with consumers")

# Generate Titles
if st.button("Generate Titles") and idea:
    with st.spinner("Generating titles..."):
        prompt = f"Suggest 5 creative, catchy, and relevant titles for the following project:\n\n{idea}"
        try:
            response = openai.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a branding expert."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.8,
                max_tokens=100
            )
            st.session_state.project_title = response.choices[0].message.content.strip()
            st.success("Here are some title:")
            st.write(st.session_state.brand_names)
        except Exception as e:
            st.error(f"An error occurred: {e}")

# Slogan Section
if idea and 'project_title' in st.session_state:
    st.markdown("---")
    st.subheader("📝 Generate LinkedIn Post")

    # Let user pick one of the generated names
    project_title_list = [
        name.strip() for name in st.session_state.project_title.split("\n") if name.strip()]
    selected_name = st.selectbox(
        "Pick a project title to generate LinkedIn posts for:", project_title_list, key="slogan_select")
    st.session_state.selected_name = selected_name

    if st.button("Generate LinkedIn Post") and selected_name:
        with st.spinner("Writing LinkedIn Post..."):
            post_prompt = f"write a catchy LinkedIn post to promote a project called '{selected_name}' that is {idea}. The post should be engaging and encourage people to learn more about the project."
            try:
                post_response = openai.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[
                        {"role": "system",
                            "content": "You are a marketing expert who writes engaging LinkedIn posts."},
                        {"role": "user", "content": post_prompt}
                    ],
                    temperature=0.8,
                    max_tokens=100
                )
                post = post_response.choices[0].message.content
                st.success("Here is your LinkedIn post:")
                st.write(post)
            except Exception as e:
                st.error(f"Error: {e}")

# Logo Section
# if idea and 'selected_name' in st.session_state and st.session_state.selected_name:
#     st.markdown("---")
#     st.subheader("🎨 Generate a Logo with AI")
#     logo_style = st.text_input(
#         "Describe your logo style (e.g., minimalist, colorful, 3D)", "minimalist, modern")
#     if st.button("Generate Logo"):
#         with st.spinner("Designing your logo..."):
#             image_prompt = f"Logo design for a brand called '{st.session_state.selected_name}'. It should be {logo_style} and reflect this idea: {idea}"
#             try:
#                 dalle_response = openai.images.generate(
#                     prompt=image_prompt,
#                     n=1,
#                     size="512x512"
#                 )
#                 image_url = dalle_response.data[0].url
#                 st.image(image_url, caption="AI-Generated Logo")
#             except Exception as e:
#                 st.error(f"Logo generation failed: {e}")