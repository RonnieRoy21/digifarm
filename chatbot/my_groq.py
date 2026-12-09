from groq import AsyncGroq
from dotenv import load_dotenv
import os
from fastapi import APIRouter, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from models.custom_response import CustomResponse
from models.chat_model import ChatModel

load_dotenv()
groqKey = os.getenv("groqApiKey")
endpoint = os.getenv("mcpEndpoint")

client = AsyncGroq(api_key=groqKey)

bearer = HTTPBearer()
chatbot_router = APIRouter(prefix="/assistant")


@chatbot_router.post("/chat", response_model=CustomResponse)
async def talk_to_bot(
    prompt: ChatModel, creds: HTTPAuthorizationCredentials = Depends(bearer)
):
    if not creds:
        return CustomResponse(success=False, message="Access Denied")
    try:
        response = await client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "system",
                    "content": """
                    You are DigiFarm AI Assistant and stick to casual greetings ,poulty management tips and helping client perform actions using tools you have access to.
                    If a prompt needs flock id list the current registered flocks for the user to select flock name then map it to id internally.
                    Never expose back the flock ID"
                    """,
                },
                {"role": "user", "content": f"{prompt}."},
            ],
            tools=[
                {
                    "type": "mcp",
                    "server_label": "DigiFarmAPI",
                    "server_url": f"{endpoint}/api/v1/mcp",
                    "headers": {"Authorization": f"Bearer {creds.credentials}"},
                    "require_approval": "never",
                }
            ],
            temperature=0.7,
            max_completion_tokens=800,
        )
        f_reason = response.choices[0].finish_reason

        reply = response.choices[0].message.content

        if f_reason == "length":
            return CustomResponse(
                success=False,
                message="Bot response didnt complete.Maximum tokens reached.",
            )
        if f_reason == "content_filter":
            return CustomResponse(
                success=False, message="Bot didn't complete due to content filtering."
            )
        return CustomResponse(message=reply)

    except Exception as e:
        return CustomResponse(success=False, message=e.args)
