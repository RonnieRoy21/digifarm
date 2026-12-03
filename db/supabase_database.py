from supabase_auth import AuthOtpResponse
from supabase import Client
from models.custom_response import CustomResponse


class SupabaseDatabase:

    def __init__(self, client: Client):
        self.supabase = client

    ##__________________________________HANDLING USER AUTHENTICATION________________________________

    async def userSignInWithSMS(self, phoneNumber: str):
        try:
            response: AuthOtpResponse = await self.supabase.auth.sign_in_with_otp(
                {"phone": phoneNumber}
            )
            return CustomResponse(
                message=f"Code was sent to {phoneNumber}", data=response
            )
        except Exception as se:
            return CustomResponse(success=False, message=se.message)

    async def verifyUserSignIn(self, phoneNumber: str, code: str):
        try:
            response = await self.supabase.auth.verify_otp(
                {"phone": phoneNumber, "token": code, "type": "sms"}
            )
            return CustomResponse(data=response)
        except Exception as se:
            return CustomResponse(success=False, message=se.message)


##___________________________________FLOCK REGISTRATION AND MANAGE______________________________


##_____________________________________EXPENSES LOGGING____________________________________


##_____________________________________EGG PRODUCTION LOGGING_______________________________


##_____________________________________SALES LOGS_____________________________________


##_______________________________________MORTALITY LOGS________________________________
