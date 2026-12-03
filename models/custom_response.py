from pydantic import BaseModel, model_validator


class CustomResponse(BaseModel):
    success: bool = True
    message: str | None = None
    data: object | None = None

    # @model_validator(mode='after')
    # def checkSuccess(self):
    #     if not self.success:
    #         len(self.message) > 0
