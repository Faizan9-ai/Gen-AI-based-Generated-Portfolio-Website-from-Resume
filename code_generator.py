import os
from groq import Groq
from dotenv import load_dotenv
from utils.llm_prompts import structured_prompt_template, website_code_prompt_template

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def call_groq(prompt):
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "system",
                "content": "You are a helpful AI assistant."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.4
    )

    return response.choices[0].message.content


def generate_structured_website_prompt(resume_text):
    prompt = structured_prompt_template(resume_text)
    return call_groq(prompt)


def generate_website_code(structured_data):
    prompt = website_code_prompt_template(structured_data)
    return call_groq(prompt)


def split_generated_code(generated_text):
    html_code = ""
    css_code = ""
    js_code = ""

    try:
        html_part = generated_text.split("---HTML---")[1].split("---CSS---")[0]
        css_part = generated_text.split("---CSS---")[1].split("---JS---")[0]
        js_part = generated_text.split("---JS---")[1]

        html_code = html_part.strip()
        css_code = css_part.strip()
        js_code = js_part.strip()

    except Exception:
        html_code = generated_text
        css_code = ""
        js_code = ""

    return html_code, css_code, js_code