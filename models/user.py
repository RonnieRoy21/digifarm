from pydantic import BaseModel


class SignInDetails(BaseModel):
    email: str
    password: str
