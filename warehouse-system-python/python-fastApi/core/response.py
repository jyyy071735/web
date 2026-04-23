from typing import Any, Optional
from pydantic import BaseModel

class ResponseModel(BaseModel):
    code: int
    msg: str
    data: Optional[Any] = None

    @classmethod
    def success(cls, data: Any = None, msg: str = "操作成功") -> dict:
        return cls(
            code=1000,
            msg=msg,
            data=data
        ).model_dump()

    @classmethod
    def error(cls, code: int = 1001, msg: str = "操作失败", data: Any = None) -> dict:
        return cls(
            code=code,
            msg=msg,
            data=data
        ).model_dump()

    @classmethod
    def token_error(cls, msg: str = "Token已失效") -> dict:
        return cls(
            code=1002,
            msg=msg
        ).model_dump()