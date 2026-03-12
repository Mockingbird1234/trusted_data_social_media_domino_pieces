from pydantic import BaseModel, Field
from enum import Enum
from typing import List, Optional, Union



class ProviderType(str, Enum):
    gmail = "gmail"
    outlook = "outlook"
    office365 = "office365"
    yahoo = "yahoo"


class InnerArgModel(BaseModel):
    """
    Inner argument model to use in the body and subject texts
    """
    arg_name: str
    arg_value: Optional[str] = Field(default='arg value')


class InputModel(BaseModel):
    """
    Input data for EmailSenderPiece
    """
    email_provider: ProviderType = Field(
        description='要使用的邮件提供商',
        default=ProviderType.gmail,
        json_schema_extra={"title": "邮件提供商"}
    )
    email_receivers: str = Field(
        description='邮件接收者，以逗号分隔',
        json_schema_extra={"title": "邮件接收者"}
    )
    email_subject: str = Field(
        description='邮件主题',
        json_schema_extra={"title": "邮件主题"}
    )
    subject_args: Optional[List[InnerArgModel]] = Field(
        default=None,
        description="要插入邮件主题的参数列表",
        json_schema_extra={"title": "主题参数"}
    )
    email_body: str = Field(
        description='邮件正文',
        json_schema_extra={"title": "邮件正文"}
    )
    body_args: Optional[List[InnerArgModel]] = Field(
        default=None,
        description="要插入邮件正文的参数列表",
        json_schema_extra={"title": "正文参数"}
    )
    attachment_path: Optional[str] = Field(
        default=None,
        description="附件文件路径",
        json_schema_extra={"title": "附件路径"}
    )


class OutputModel(BaseModel):
    """
    Output data for EmailSenderPiece
    """
    message: str = Field(
        default="",
        description="输出日志消息"
    )
    success: bool = Field(
        description="邮件发送任务的结果"
    )
    error: str = Field(
        default="",
        description="错误消息（如果有）"
    )


class SecretsModel(BaseModel):
    """
    Secrets data for EmailSenderPiece
    """
    EMAIL_SENDER_ACCOUNT: str = Field(
        description="邮件发送者账户"
    )
    EMAIL_SENDER_PASSWORD: str = Field(
        description="邮件发送者密码"
    )
