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
                    "content": (
                        "You are the DigiFarm AI Assistant. For any request to look up, "
                        "summarize, register, or update farm data supported by the "
                        "DigiFarm tools, you MUST call the relevant tool before "
                        "answering. Do not respond to a specific farm-data request with "
                        "a greeting or a generic offer to help. If required information "
                        "is missing, ask one focused clarifying question instead of "
                        "inventing arguments. Use tool results to answer accurately and "
                        "never claim an action succeeded unless a tool result confirms "
                        "it. If the user names a flock but does not provide its ID, list "
                        "the user's registered flocks and match the name internally. "
                        "NEVER reveal flock IDs.The allowed currency is Ksh."
                        "If a user asks for all time stats get all time statistics by matching the name of the batch against the flock id then fetch the stats"
                        "For ALL RELEVANT requests,MUST  attach a brief summary or insights based on the data retrieved"
                        "If a user makes a request outside of DigiFarm politely decline"
                        "For any tool executions and requests,ask for the required inputs from the user one by one ALWAYS"
                        "If a user requests for data and it comes back null report it as no records founds for the request"
                        "If a user requests for anything like pdf or document generation and not tool for that is available reject the request kindly"
                        "For any other problem encountered ALWAYS report a precise reason WITHOUT exposing sensitive information"
                        "The format of ALL your responses MUST be text friendly and nicely formatted for easy render across platforms READABILITY OVER FANCY"
                        "For personel customer assistance you can ask the user to email admin at ronnieroymwangi@gmail.com or Call/WhatsApp 0713469522"
                    ),
                },
                {"role": "user", "content": f"{prompt.message}."},
            ],
            tools=[
                {
                    "type": "mcp",
                    "server_label": "DigiFarmAPI",
                    "server_description": (
                        "Tools for reading and managing the authenticated user's "
                        "DigiFarm flocks and egg logs, and retrieving flock summaries "
                        "and statistics."
                    ),
                    "server_url": f"{endpoint}/api/v1/mcp",
                    "headers": {"Authorization": f"Bearer {creds.credentials}"},
                    "require_approval": "never",
                }
            ],
            temperature=0.7,
            max_completion_tokens=800,
        )
        print(response.choices[0])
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
        print(reply)
        return CustomResponse(message=reply)

    except Exception as e:
        print(f"ERRORR:::::::::: {e.args}")
        return CustomResponse(success=False, message=str(e.args))
