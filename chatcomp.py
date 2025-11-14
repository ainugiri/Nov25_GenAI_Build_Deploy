from openai import OpenAI

endpoint = "https://ainuoaiserv.openai.azure.com/openai/v1/"
deployment_name = "gpt-4o-mini"
api_key = "you key here"

client = OpenAI(
    base_url=endpoint,
    api_key=api_key
)
inp = input("Please enter your question: ")
completion = client.chat.completions.create(
    model=deployment_name,
    messages=[
        {
            "role": "user",
            "content": inp,
        }
    ],
)

print(completion.choices[0].message)