from pydantic import BaseModel, Field
from enum import Enum
from typing import Optional
from datetime import date

class OrderBy(str, Enum):
    """
    The order in which the videos are returned.
    """
    date = "date"
    rating = "rating"
    relevance = "relevance"
    title = "title"
    view_count = "viewCount"

class VideoDuration(str, Enum):
    """
    The duration of the video.
    """
    any = "any"
    # Only include videos longer than 20 minutes
    long = "long"
    # Only include videos that are between 4 and 20 minutes long (inclusive)
    medium = "medium"
    # Only include videos that are less than four minutes long
    short = "short"

class InputModel(BaseModel):
    """
    Input data for YoutubeListVideosPiece
    """
    channel_username: str = Field(
        default=None,
        description='Youtube频道的用户名',
        json_schema_extra={"title": "频道用户名"}
    )
    max_videos: int = Field(
        default=10,
        description='要返回的最大视频数量',
        gt=0,
        json_schema_extra={"title": "最大视频数量"}
    )
    published_at_or_after: Optional[date] = Field(
        default=None,
        description='筛选在指定日期或之后创建的视频',
        json_schema_extra={"title": "发布日期之后"}
    )
    published_at_or_before: Optional[date] = Field(
        default=None,
        description='筛选在指定日期或之前创建的视频',
        json_schema_extra={"title": "发布日期之前"}
    )
    order_by: OrderBy = Field(
        default=OrderBy.date,
        description='视频返回的排序方式',
        title="Order By",
        json_schema_extra={"title": "排序方式"}
    )
    video_duration: VideoDuration = Field(
        default=VideoDuration.any,
        description='视频的时长',
        title="Video Duration",
        json_schema_extra={"title": "视频时长"}
    )
    return_only_urls: bool = Field(
        default=False,
        description='如果为True,则仅返回视频的URL',
        title="Return only urls",
        json_schema_extra={"title": "仅返回URL"}
    )


class OutputModel(BaseModel):
    """
    Output data for YoutubeListVideosPiece
    """
    message: str = Field(
        default="",
        description="要记录的输出消息"
    )
    videos_list: list = Field(
        description="包含视频信息的列表"
    )


class SecretsModel(BaseModel):
    """
    Secrets data for YoutubeListVideosPiece
    """
    YOUTUBE_API_KEY: str = Field(
        description="Youtube Data API密钥"
    )
