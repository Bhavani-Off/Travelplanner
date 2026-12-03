
from groq import AsyncGroq

from config import GROQ_API_KEY, GROQ_MODEL


# Shared Groq client
client = AsyncGroq(
    api_key=GROQ_API_KEY
)


class Agent:

    def __init__(
        self,
        name,
        instructions,
        tools=None,
        max_steps=3
    ):
        self.name = name
        self.instructions = instructions
        self.tools = tools or []
        self.max_steps = max_steps

    async def ask_llm(self, user_request):

        response = await client.chat.completions.create(

            model=GROQ_MODEL,

            messages=[
                {
                    "role": "system",
                    "content": self.instructions
                },
                {
                    "role": "user",
                    "content": str(user_request)
                }
            ],

            max_completion_tokens=500,
            temperature=0.3
        )

        return response.choices[0].message.content


def agentAsTool(agent):

    async def execute(user_request):

        result = await agent.run(user_request)

        return result

    return {
        "name": agent.name,
        "description": agent.instructions,
        "execute": execute
    }


