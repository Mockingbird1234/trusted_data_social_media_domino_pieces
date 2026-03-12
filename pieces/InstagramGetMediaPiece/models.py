from pydantic import BaseModel, Field
from enum import Enum
from typing import Optional
from datetime import date

class OutputTypeType(str, Enum):
    python_list = "python_list"
    string = "string"
    json_string = "json_string"


class FilterMediaTypes(str, Enum):
    ALL = "ALL"
    IMAGE = "IMAGE"
    VIDEO = "VIDEO"
    CAROUSEL_ALBUM = "CAROUSEL_ALBUM"

class OrderBy(str, Enum):
    like_count = "Likes Descending"
    comments = "Comments Descending"
    timestamp = "Date Descending"

class InputModel(BaseModel):
    """
    Get Instagram Media Input
    """
    facebook_page_name: str = Field(
        ...,
        description = "连接到Instagram账户的Facebook页面",
        json_schema_extra={"title": "Facebook页面名称"}
    )
    max_items: int = Field(
        default=25,
        description="返回的最大项数",
        json_schema_extra={"title": "最大项数"}
    )
    filter_media_type: FilterMediaTypes = Field(
        default=FilterMediaTypes.ALL,
        description="选择要返回的媒体类型",
        json_schema_extra={"title": "媒体类型筛选"}
    )
    order_by: OrderBy = Field(
        default=OrderBy.timestamp.value,
        description="按字段排序响应结果。这是一个后处理步骤",
        json_schema_extra={"title": "排序方式"}
    )
    after_publish_date: Optional[date] = Field(
        default=None,
        description="发布日期之后",
        json_schema_extra={"title": "发布日期之后"}
    )
    output_type: OutputTypeType = Field(
        default=OutputTypeType.string,
        description="输出类型",
        json_schema_extra={"title": "输出类型"}
    )
    id_field: bool = Field(
        default=True,
        description="如果为true，将返回id字段",
        json_schema_extra={"title": "ID字段"}
    )
    media_type_field: bool = Field(
        default=True,
        description="如果为true，将返回media_type字段",
        json_schema_extra={"title": "媒体类型字段"}
    )
    caption_field: bool = Field(
        default=True,
        description="如果为true，将返回caption字段",
        json_schema_extra={"title": "标题字段"}
    )
    like_count_field: bool = Field(
        default=True,
        description="如果为true，将返回like_count字段",
        json_schema_extra={"title": "点赞数字段"}
    )
    comments_count_field: bool = Field(
        default=True,
        description="如果为true，将返回comments_count字段",
        json_schema_extra={"title": "评论数字段"}
    )
    permalink_field: bool = Field(
        default=True,
        description="如果为true，将返回permalink字段",
        json_schema_extra={"title": "永久链接字段"}
    )
    timestamp_field: bool = Field(
        default=True,
        description="如果为true，将返回timestamp字段",
        json_schema_extra={"title": "时间戳字段"}
    )
    comments_field: bool = Field(
        default=True,
        description="如果为true，将返回comments字段",
        json_schema_extra={"title": "评论字段"}
    )

class OutputModel(BaseModel):
    """
    Get Instagram Media Output
    """
    media_list: list = Field(
        default=None,
        description="Instagram媒体帖子列表"
    )
    media_string: str = Field(
        default=None,
        description="Instagram媒体帖子字符串"
    )
    media_json_string: str = Field(
        default=None,
        description="Instagram媒体帖子JSON字符串"
    )


class SecretsModel(BaseModel):
    """
    Get Instagram Media Secrets
    """
    INSTAGRAM_APP_ID: str = Field(
        ...,
        description = "Facebook应用的ID"
    )
    INSTAGRAM_APP_SECRET: str = Field(
        ...,
        description = "Facebook应用密钥"
    )
    INSTAGRAM_ACCESS_TOKEN: str = Field(
        ...,
        description="Facebook应用的长期令牌"
    )