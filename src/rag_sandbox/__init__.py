from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    base_url="http://localhost:11434/v1",
)




response = client.responses.create(
    model="prutser/gemma-4-26B-A4B-it-ara-abliterated:Q4_K_S",
    extra_body={"think": False},
    input=[
        {"role": "system", "content": ""},
        {"role": "system", "content": ""},
        {"role": "system", "content": ""},
        {"role": "user", "content": "whats a good python library for rendering MD "},

        ]
)

print(response.output_text)