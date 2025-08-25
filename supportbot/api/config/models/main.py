from pydantic import BaseModel, SecretStr, AnyUrl

class ApiConfig(BaseModel):
    username: str
    password: SecretStr
    base_url: AnyUrl