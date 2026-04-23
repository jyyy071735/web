
from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse
from jwt.exceptions import PyJWTError
from sqlalchemy.exc import SQLAlchemyError
from core.response import ResponseModel



class CustomException(Exception):
    def __init__(self, msg: str = None, code: int = 1001):
        self.msg = msg or "操作失败"
        self.code = code

class TokenException(CustomException):
    def __init__(self, msg: str = "Token已失效"):
        super().__init__(msg=msg, code=1002)

def setup_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(CustomException)
    async def custom_exception_handler(request: Request, exc: CustomException):
        return JSONResponse(
            status_code=status.HTTP_200_OK,
            content=ResponseModel.error(code=exc.code, msg=exc.msg)
        )

    @app.exception_handler(PyJWTError)
    async def jwt_exception_handler(request: Request, exc: PyJWTError):
        return JSONResponse(
            status_code=status.HTTP_200_OK,
            content=ResponseModel.token_error()
        )

    @app.exception_handler(SQLAlchemyError)
    async def sqlalchemy_exception_handler(request: Request, exc: SQLAlchemyError):
        error_msg = f"数据库操作失败: {str(exc)}"
        return JSONResponse(
            status_code=status.HTTP_200_OK,
            content=ResponseModel.error(msg=error_msg)
        )

    @app.exception_handler(Exception)
    async def global_exception_handler(request: Request, exc: Exception):
        return JSONResponse(
            status_code=status.HTTP_200_OK,
            content=ResponseModel.error(msg=str(exc))
        )