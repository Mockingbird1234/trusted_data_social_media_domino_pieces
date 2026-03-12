from pydantic import BaseModel, Field


class InputModel(BaseModel):
    """
    ImgurDeleteImagePiece input model
    """
    image_delete_hash: str = Field(
        description="要删除的图像的删除哈希值",
        json_schema_extra={"title": "图像删除哈希值"}
    )


class OutputModel(BaseModel):
    """
    ImgurDeleteImagePiece output model
    """
    deletion_status: int = Field(
        default=None,
        description="删除状态",
    )

class SecretsModel(BaseModel): 
    """
    ImgurDeleteImagePiece secrets model
    """   
    IMGUR_ACCESS_TOKEN: str = Field(
        description="Imgur应用的用户访问令牌"
    )