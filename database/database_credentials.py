
from pydantic import SecretStr, BaseModel, ConfigDict


class DatabaseCredentials(BaseModel):
    model_config = ConfigDict(frozen=True)

    username: str
    password: SecretStr
