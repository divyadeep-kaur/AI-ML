from openai import OpenAI
client = OpenAI() #api
response = client.responses.create(
    model="gpt-4.1-mini",
    input="In one sentence what is CS50?"
)
print(response.output[0].content[0].text)