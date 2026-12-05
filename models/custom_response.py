from pydantic import BaseModel, model_validator


class CustomResponse(BaseModel):
    success: bool = True
    message: str | tuple | None = None
    data: object | str | None = None

    # @model_validator(mode='after')
    # def checkSuccess(self):
    #     if not self.success:
    #         len(self.message) > 0
