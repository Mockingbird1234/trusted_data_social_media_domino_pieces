from pydantic import BaseModel, Field
from typing import Optional


class InputModel(BaseModel):
    """
    ImgurImageUploaderPiece input model
    """
    image_path: str = Field(
        description="图像路径",
        json_schema_extra={"title": "图像路径"}
    )
    image_title: Optional[str] = Field(
        default=None,
        description="图像标题",
        json_schema_extra={"title": "图像标题"}
    )
    image_description: Optional[str] = Field(
        default=None,
        description="图像描述",
        json_schema_extra={"title": "图像描述"}
    )
    id_as_output: bool = Field(
        default=True,
        description="如果为true，将返回图像ID作为输出",
        json_schema_extra={"title": "输出图像ID"}
    )
    title_as_output: bool = Field(
        default=True,
        description="如果为true，将返回图像标题作为输出",
        json_schema_extra={"title": "输出图像标题"}
    )
    description_as_output: bool = Field(
        default=True,
        description="如果为true，将返回图像描述作为输出",
        json_schema_extra={"title": "输出图像描述"}
    )
    delete_hash_as_output: bool = Field(
        default=True,
        description="如果为true，将返回图像删除哈希值作为输出",
        json_schema_extra={"title": "输出删除哈希值"}
    )
    url_as_output: bool = Field(
        default=True,
        description="如果为true，将返回图像链接作为输出",
        json_schema_extra={"title": "输出图像链接"}
    )


class OutputModel(BaseModel):
    """
    ImgurImageUploaderPiece output model
    """
    image_id: str = Field(
        default="",
        description="图像ID",
    )
    image_title: str = Field(
        default="",
        description="图像标题",
    )
    image_description: str = Field(
        default="",
        description="图像描述",
    )
    image_delete_hash: str = Field(
        description="上传图像的删除哈希值",
    )
    image_url: str = Field(
        default=None,
        description="上传图像的URL",
    )


class SecretsModel(BaseModel): 
    """
    ImgurImageUploaderPiece secrets model
    """   
    IMGUR_CLIENT_ID: str = Field(
        description="Imgur应用的客户端ID"
    )