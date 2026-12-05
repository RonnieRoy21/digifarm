from supabase import Client, SupabaseException
from pydantic import ValidationError
from supabase_auth import AuthResponse, UserResponse
from models.daily_sumarry_model import DailySummaryModel
from models.egg_log_model import EggLogRequestModel, EggLogResponseModel
from models.flock_expense_model import (
    FlockExpenseRequestModel,
    FlockExpenseResponseModel,
)
from models.flock_model import FlockResponseModel, FlockRequestModel
from models.flock_stats_model import FlockStatisticsModel
from models.mortality_log import MortalityRequestModel, MortalityResponseModel
from models.sale_model import SaleRequestModel, SaleResponseModel
from models.user import SignInDetails
from models.custom_response import CustomResponse
from datetime import date


class SupabaseDatabase:

    def __init__(self, client: Client):
        self.supabase = client

    ##__________________________________HANDLING USER AUTHENTICATION________________________________
    async def signInWithEmail(self, creds: SignInDetails):
        try:
            response: AuthResponse = await self.supabase.auth.sign_in_with_password(
                {
                    "email": creds.email,
                    "password": creds.password,
                }
            )
            if not response.user:
                return CustomResponse(success=False, message="No user Found")
            return CustomResponse(
                message="Login Success", data=response.session.access_token
            )
        except (Exception, SupabaseException, ValidationError, ValueError) as e:
            return CustomResponse(success=False, message=str(e.args))

    async def signUpWithEmail(self, creds: SignInDetails):
        try:
            response: AuthResponse = await self.supabase.auth.sign_up(
                {"email": creds.email, "password": creds.password}
            )

            if not response.user:
                return CustomResponse(
                    success=False, message="Account NOT created.Try again"
                )
            return CustomResponse(
                message="Account Created Successfult",
            )
        except (Exception, SupabaseException, ValidationError, ValueError) as e:
            return CustomResponse(
                success=False,
                message=str(e.args),
            )

    async def getUserFromJWT(self, token: str):
        try:
            response: UserResponse = await self.supabase.auth.get_user(token)
            if response.user:
                return CustomResponse(data=response.user)
            return CustomResponse(success=False, message="No user Found")
        except (Exception, SupabaseException, ValidationError, ValueError) as e:
            return CustomResponse(success=False, message=str(e.args))

    ##___________________________________FLOCK REGISTRATION AND MANAGE______________________________

    # register flock
    async def registerFlock(self, flock: FlockRequestModel, user: str):
        try:
            response = (
                await self.supabase.from_("flocks")
                .insert(flock.model_dump())
                .eq("user_id", user)
                .select("*")
                .single()
                .execute()
            )
            if not response.data:
                return CustomResponse(
                    success=False,
                    message="Flock NOT registered",
                )
            registered_flock = FlockResponseModel.model_validate(response.data)
            return CustomResponse(
                data=registered_flock, message="Flock Registered Successfully"
            )
        except (Exception, SupabaseException, ValidationError, ValueError) as e:
            return CustomResponse(success=False, message=str(e.args))

    # get all flocks
    async def fetchAllFlocks(self, user: str):
        try:
            response = (
                await self.supabase.from_("flocks")
                .select("*")
                .eq("user_id", user)
                .execute()
            )
            if not response.data:
                return CustomResponse(message="No flocks registered")

            flocks = [FlockResponseModel.model_validate(r) for r in response.data]
            return CustomResponse(data=flocks, message="All flocks retrieved")
        except (Exception, SupabaseException, ValidationError, ValueError) as e:
            return CustomResponse(success=False, message=str(e.args))

    # get single flock
    async def fetchSingleFlock(self, user: str, id: str):
        try:
            response = (
                await self.supabase.from_("flocks")
                .select("*")
                .eq("user_id", user)
                .eq("id", id)
                .single()
                .execute()
            )
            if not response.data:
                return CustomResponse(message="No flock found with that ID")
            flock = FlockResponseModel.model_validate(response.data)

            return CustomResponse(data=flock)
        except (Exception, SupabaseException, ValidationError, ValueError) as e:
            return CustomResponse(success=False, message=str(e.args))

    # update flock
    async def updateFlock(
        self, updatedFlock: FlockRequestModel, user: str, flockId: str
    ):
        try:
            response = (
                await self.supabase.from_("flocks")
                .update(updatedFlock.model_dump())
                .eq("id", flockId)
                .eq("user_id", user)
                .select("*")
                .single()
                .execute()
            )
            if not response.data:
                return CustomResponse(success=False, message="Flock NOT  updated flock")
            updated = FlockResponseModel.model_validate(response.data)
            return CustomResponse(data=updated, message="Flock updated")
        except (Exception, SupabaseException, ValidationError, ValueError) as e:
            return CustomResponse(success=False, message=str(e.args))

    # delete flock
    async def deleteFlockById(self, user: str, id: str):
        try:
            response = (
                await self.supabase.from_("flocks")
                .delete()
                .eq("user_id", user)
                .eq("id", id)
                .select("*")
                .execute()
            )
            if not response.data:
                return CustomResponse(success=False, message="Flock NOT deleted")
            record = FlockResponseModel.model_validate(response.data)
            return CustomResponse(message="Flock deleted successfully", data=record)
        except (Exception, SupabaseException, ValidationError, ValueError) as e:
            return CustomResponse(success=False, message=str(e.args))

    ##_____________________________________EXPENSES LOGGING____________________________________

    # add an expense
    async def recordFlockExpense(
        self, flockId: str, user: str, expense: FlockExpenseRequestModel
    ):
        try:
            response = (
                await self.supabase.from_("expenses")
                .insert(expense.model_dump())
                .eq("user_id", user)
                .eq("flock_id", flockId)
                .select("*")
                .single()
                .execute()
            )
            if not response.data:
                return CustomResponse(success=False, message="Exepnse NOT recorded")
            registered_expense = FlockExpenseResponseModel.model_validate(response.data)
            return CustomResponse(
                message="Exepnse recorded successfully", data=registered_expense
            )
        except (Exception, SupabaseException, ValidationError, ValueError) as e:
            return CustomResponse(success=False, message=str(e.args))

    # get all expenses
    async def fetchAllExpenses(
        self,
    ):
        try:
            response = await self.supabase.from_("expenses").select("*").execute()
            if not response.data:
                return CustomResponse(message="No Expense records saved yet")
            records = [
                FlockExpenseResponseModel.model_validate(r) for r in response.data
            ]

            return CustomResponse(message="Records retrieved", data=records)
        except (Exception, SupabaseException, ValidationError, ValueError) as e:
            return CustomResponse(success=False, message=str(e.args))

    # update an expense record
    async def updateExpense(self, updatedExp: FlockExpenseRequestModel, expId: str):
        try:
            response = (
                await self.supabase.from_("expenses")
                .update(updatedExp.model_dump())
                .eq("id", expId)
                .select("*")
                .single()
                .execute()
            )

            if not response.data:
                return CustomResponse(
                    success=False, message="Expense record NOT updated"
                )
            record = FlockExpenseResponseModel.model_validate(response.data)

            return CustomResponse(
                message="Expense record updated successfully", data=record
            )
        except (Exception, SupabaseException, ValidationError, ValueError) as e:
            return CustomResponse(success=False, message=str(e.args))

    async def deleteExpenseById(self, expId: str):
        try:
            response = (
                await self.supabase.from_("expenses")
                .delete()
                .eq("id", expId)
                .select("*")
                .execute()
            )
            if not response.data:
                return CustomResponse(
                    success=False, message="Expense record NOT deleted"
                )
            record = FlockExpenseResponseModel.model_validate(response.data)
            return CustomResponse(
                message="Expense record deleted successfully", data=record
            )

        except (Exception, SupabaseException, ValidationError, ValueError) as e:
            return CustomResponse(success=False, message=str(e.args))

    ##_____________________________________EGG PRODUCTION LOGGING_______________________________
    # get all egg logs
    async def getAllEggLogs(
        self,
    ):
        try:
            response = await self.supabase.from_("egg_logs").select("*").execute()

            if not response.data:
                return CustomResponse(success=False, message="No Egg logs recorded yet")

            records = [EggLogResponseModel.model_validate(r) for r in response.data]

            return CustomResponse(message="Egg logs retrieved", data=records)

        except (Exception, SupabaseException, ValidationError, ValueError) as e:
            return CustomResponse(success=False, message=str(e.args))

    # insert egg log
    async def recordEggLog(self, log: EggLogRequestModel):
        try:
            response = (
                await self.supabase.from_("egg_logs")
                .insert(log.model_dump())
                .select("*")
                .execute()
            )
            if not response.data:
                return CustomResponse(success=False, message="Record NOT saved")
            record = EggLogResponseModel.model_validate(response.data)
            return CustomResponse(message="Egg Log saved successfully", data=record)
        except (Exception, SupabaseException, ValidationError, ValueError) as e:
            return CustomResponse(success=False, message=str(e.args))

    # update egg log
    async def updateEggLog(self, updatedLog: EggLogRequestModel, eggLogId: str):
        try:
            response = (
                await self.supabase.from_("egg_logs")
                .update(updatedLog.model_dump())
                .eq("id", eggLogId)
                .select("*")
                .execute()
            )

            if not response.data:
                return CustomResponse(success=False, message="Record NOT updated")
            record = EggLogResponseModel.model_validate(response.data)
            return CustomResponse(message="Egg Log updated successfully", data=record)
        except (Exception, SupabaseException, ValidationError, ValueError) as e:
            return CustomResponse(success=False, message=str(e.args))

    # delete egg log
    async def deleteEggLog(self, logId: str):
        try:
            response = (
                await self.supabase.from_("egg_logs")
                .delete()
                .eq("id", logId)
                .select("*")
                .execute()
            )

            if not response.data:
                return CustomResponse(success=False, message="Record NOT updated")
            record = EggLogResponseModel.model_validate(response.data)
            return CustomResponse(message="Egg Log deleted successfully", data=record)
        except (Exception, SupabaseException, ValidationError, ValueError) as e:
            return CustomResponse(success=False, message=str(e.args))

    ##_____________________________________SALES LOGS_____________________________________
    # add sale
    async def recordSale(self, sale: SaleRequestModel):

        try:
            response = (
                await self.supabase.from_("sales")
                .insert(sale.model_dump())
                .select("*")
                .execute()
            )
            if not response.data:
                return CustomResponse(success=False, message="Sale NOT  saved")
            record = SaleResponseModel.model_validate(response.data)
            return CustomResponse(message="Sale saved successfully", data=record)
        except (Exception, SupabaseException, ValidationError, ValueError) as e:
            return CustomResponse(success=False, message=str(e.args))

    # get sales
    async def getAllSales(
        self,
    ):
        try:
            response = await self.supabase.from_("sales").select("*").execute()
            if not response.data:
                return CustomResponse(message="No sales recorded yet")
            records = [SaleResponseModel.model_validate(r) for r in response.data]
            return CustomResponse(message="Records retrieved", data=records)
        except (Exception, SupabaseException, ValidationError, ValueError) as e:
            return CustomResponse(success=False, message=str(e.args))

    # update sales
    async def updateSale(self, updatedSale: SaleRequestModel, saleId: str):
        try:
            response = (
                await self.supabase.from_("sales")
                .update(updatedSale.model_dump())
                .eq("id", saleId)
                .select("*")
                .execute()
            )
            if not response.data:
                return CustomResponse(success=False, message="Sale NOT updated")
            record = SaleResponseModel.model_validate(response.data)
            return CustomResponse(message="Sale updated", data=record)
        except (Exception, SupabaseException, ValidationError, ValueError) as e:
            return CustomResponse(success=False, message=str(e.args))

    # delete sale
    async def deleteSale(self, saleId: str):
        try:
            response = (
                await self.supabase.from_("sales")
                .delete()
                .eq("id", saleId)
                .select("*")
                .execute()
            )
            if not response.data:
                return CustomResponse(success=False, message="Sale NOT deleted")
            record = SaleResponseModel.model_validate(response.data)
            return CustomResponse(message="Sale deleted successfully", data=record)
        except (Exception, SupabaseException, ValidationError, ValueError) as e:
            return CustomResponse(success=False, message=str(e.args))

    ##_______________________________________MORTALITY LOGS________________________________

    # add mortality log
    async def recordMortalityLog(self, mortalityLog: MortalityRequestModel):
        try:
            response = (
                await self.supabase.from_("mortality_logs")
                .insert(mortalityLog.model_dump())
                .select("*")
                .execute()
            )

            if not response.data:
                return CustomResponse(success=False, message="Mortality Log NOT saved")
            record = SaleResponseModel.model_validate(response.data)
            return CustomResponse(message="Mortality log successfully", data=record)
        except (Exception, SupabaseException, ValidationError, ValueError) as e:
            return CustomResponse(success=False, message=str(e.args))

    # get mortality logs
    async def getAllMortalityLogs(self):
        try:
            response = await self.supabase.from_("mortality_logs").select("*").execute()
            if not response.data:
                return CustomResponse(message="No mortality logs recorded yet.")
            records = [MortalityResponseModel.model_validate(r) for r in response.data]
            return CustomResponse(message="Retrieved mortality logs", data=records)
        except (Exception, SupabaseException, ValidationError, ValueError) as e:
            return CustomResponse(success=False, message=str(e.args))

    # update mortality
    async def updateMortalityLog(self, updatedLog: MortalityRequestModel, logId: str):
        try:
            response = (
                await self.supabase.from_("mortality_logs")
                .update(updatedLog.model_dump())
                .eq("id", logId)
                .select("*")
                .execute()
            )
            if not response.data:
                return CustomResponse(message="Mortality log NOT updated.")
            record = MortalityResponseModel.model_validate(response.data)
            return CustomResponse(message="Mortality log updated", data=record)
        except (Exception, SupabaseException, ValidationError, ValueError) as e:
            return CustomResponse(success=False, message=str(e.args))

    # delete mortality log
    async def deleteMortalityLog(self, logId: str):
        try:
            response = (
                await self.supabase.from_("mortality_logs")
                .delete()
                .eq("id", logId)
                .select("*")
                .execute()
            )

            if not response.data:
                return CustomResponse(message="Mortality log NOT deleted.")
            record = MortalityResponseModel.model_validate(response.data)
            return CustomResponse(message="Mortality log deleted", data=record)

        except (Exception, SupabaseException, ValidationError, ValueError) as e:
            return CustomResponse(success=False, message=str(e.args))

    ##___________________________________FLOCK STATS__________________________________________

    # fetch statistics
    async def fetchStatistics(self, flock_id: str):
        try:
            response = (
                await self.supabase.from_("flock_stats")
                .select("*")
                .eq("flock_id", flock_id)
                .execute()
            )

            if not response.data:
                return CustomResponse(message="No statistics yet")
            records = [FlockStatisticsModel.model_validate(r) for r in response.data]
            return CustomResponse(message="Retrieved flock statistics", data=records)

        except (Exception, SupabaseException, ValidationError, ValueError) as e:
            return CustomResponse(success=False, message=str(e.args))

    ##____________________________________________DAILY SUMMARY__________________________________

    #  fetch daily summary
    async def fetchDailySummary(self, flock_id: str):
        try:
            today = date.today()
            response = (
                await self.supabase.from_("daily_summary")
                .select("*")
                .eq("day", today)
                .eq("flock_id", flock_id)
                .execute()
            )

            if not response.data:
                return CustomResponse(message="No Summary available for today")

            summary = DailySummaryModel.model_validate()
            return CustomResponse(message="Daily summary retrieved", data=summary)
        except (Exception, SupabaseException, ValidationError, ValueError) as e:
            return CustomResponse(success=False, message=str(e.args))
