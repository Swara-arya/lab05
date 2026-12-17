
from openai import OpenAI
from config import GROQ_API_KEY, llm_config

# Connect to Groq
client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1"
)

try:
    response = client.chat.completions.create(
        model=llm_config["config_list"][0]["model"],
        messages=[
            {
                "role": "user",
                "content": "Explain Artificial Intelligence in two simple sentences."
            }
        ],
        temperature=0.3
    )

    print("\nGroq Connection Successful!")
    print("\nAI Response:")
    print(response.choices[0].message.content)

except Exception as e:
    print("\nConnection Failed!")
    print("Error:", e)
