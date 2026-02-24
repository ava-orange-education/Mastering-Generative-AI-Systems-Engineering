from openai import OpenAI
# Initialize the OpenAI client
client = OpenAI(api_key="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")
# Define the prompt
prompt = (
    "Explain how to fine-tune a language model for legal text summarization."
)
# Generate response
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "user", "content": prompt}
    ],
    max_tokens=100,
    temperature=0.4
)
# Print the response
print(response.choices[0].message.content)