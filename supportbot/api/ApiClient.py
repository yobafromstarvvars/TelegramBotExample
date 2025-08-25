import aiohttp



class ApiClient:
    def __init__(self):
        self.auth = aiohttp.BasicAuth(
            login="",
            password=""
        )
        self.url = "" + "{action}/"

    async def __aenter__(self):
        self.session = aiohttp.ClientSession(auth=self.auth)
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.session.close()


    @staticmethod
    async def validate_response(response):
        default_res = {
            "success": False,
            "error_code": None,
            "message": "Server response was invalid",
            "data": None
        }

        try:
            return await response.json()
        except aiohttp.client_exceptions.ContentTypeError:
            default_res["data"] = await response.text()
            return default_res


    async def log_message(
            self,
            telegram_message_id: int,
            telegram_user: int,
            text: str
    ) -> str:
        data = {
            "telegram_message_id": telegram_message_id,
            "telegram_user": telegram_user,
            "text": text
        }
        response = await self.session.post(self.url.format(action="message"), json=data)
        return await ApiClient.validate_response(response)


    async def get_ticket(self, ticket_id) -> str:
        data = {
            "id": ticket_id,
        }
        response = await self.session.get(self.url.format(action="ticket"), json=data)
        return await response.json()

    async def get_employees(self, value: str = None, search_by: str = None) -> list:
        data = {
            "value": value,
            "search_by": search_by,
        }
        response = await self.session.get(self.url.format(action="emploeyee"), params=data)
        return await ApiClient.validate_response(response)

