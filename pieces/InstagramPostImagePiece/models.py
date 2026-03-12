from pydantic import BaseModel, Field
from typing import Optional, List


class InputModel(BaseModel):
    """
    InstagramPostImagePiece input model
    """
    image_url: str = Field(
        ...,
        description="图片的公开URL",
        json_schema_extra={"title": "图片URL"}
    )
    caption: str = Field(
        default="",
        description="帖子标题",
        json_schema_extra={"title": "帖子标题"}
    )
    hashtags: List[str] = Field(
        default=[],
        description="附加到标题底部的可选标签",
        json_schema_extra={"title": "标签"}
    )
    facebook_page_name: str = Field(
        ...,
        description = "连接到Instagram账户的Facebook页面",
        json_schema_extra={"title": "Facebook页面名称"}
    )

class OutputModel(BaseModel):
    """
    InstagramPostImagePiece output model
    """
    message: str = Field(
        default="",
        description="要记录的输出消息"
    )
    post_id: str = Field(
        description="帖子ID"
    )
    post_link: str = Field(
        description="帖子链接"
    )


class SecretsModel(BaseModel):
    """
    InstagramPostImagePiece secrets model
    """
    INSTAGRAM_APP_ID: str = Field(
        ...,
        description = "来自Facebook应用的ID"
    )
    INSTAGRAM_APP_SECRET: str = Field(
        ...,
        description = "来自Facebook应用的密钥"
    )
    INSTAGRAM_ACCESS_TOKEN: str = Field(
        ...,
        description="从Facebook应用获取的访问令牌"
    )