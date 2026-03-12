from pydantic import BaseModel, Field
from enum import Enum


class OutputTypeType(str, Enum):
    audio = "audio"
    video = "video"


class InputModel(BaseModel):
    """
    Input data for YoutubeDownloadPiece
    """
    url: str = Field(
        description='要下载的视频的URL',
        json_schema_extra={"title": "视频URL"}
    )
    output_type: OutputTypeType = Field(
        description='要下载的输出文件类型',
        default=OutputTypeType.audio,
        json_schema_extra={"title": "输出文件类型"}
    )


class OutputModel(BaseModel):
    """
    Output data for YoutubeDownloadPiece
    """
    message: str = Field(
        default="",
        description="要记录的输出消息"
    )
    file_path: str = Field(
        description="下载文件的路径"
    )