
import asyncio
from groq import AsyncGroq
from groq import AuthenticationError, NotFoundError, RateLimitError
from config import GROQ_API_KEY, GROQ_MODEL

client = AsyncGroq(api_key=GROQ_API_KEY)


async def test_connection():

    try:
        # Step 1: Check available models
        print("\nChecking available Groq models...\n")

        models = await client.models.list()

        available_models = [
            model.id for model in models.data
        ]

        for model in available_models:
            print(model)

        # Step 2: Check configured model
        if GROQ_MODEL not in available_models:
            print("\nConfigured model is not available:")
            print(GROQ_MODEL)
            print("\nChoose one model from the list above.")
            return

        # Step 3: Send a test message
        print("\nConnecting to Groq...\n")

        response = await client.chat.completions.create(
            model=GROQ_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful AI assistant."
                },
                {
                    "role": "user",
                    "content": "Hello! Are you connected? Reply in one sentence."
                }
            ],
            max_completion_tokens=200,
            temperature=0.3
        )

        # Step 4: Print response
        print("Groq connection successful!")
        print("\nClaude/Groq response:")
        print(response.choices[0].message.content)

    except AuthenticationError:
        print("Invalid Groq API key. Check your .env file.")

    except NotFoundError:
        print("Model not found. Check GROQ_MODEL in .env.")

    except RateLimitError:
        print("Groq rate limit reached. Try again later.")

    except Exception as error:
        print("Connection failed:", error)


if __name__ == "__main__":
    asyncio.run(test_connection())
