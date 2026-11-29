from typing import Optional
from bson import ObjectId  # pyright: ignore[reportMissingImports]
from pydantic import BaseModel, Field  # pyright: ignore[reportMissingImports]    
from typing import Optional
from datetime import datetime   



class Asset(BaseModel):
    id: Optional[str] = Field(default=None, alias="_id")
    asset_project_id: str
    asset_name: str
    asset_description: Optional[str] = None
    asset_type: str
    asset_path: str
    asset_size: Optional[int] = None
    asset_config: Optional[dict] = None
    created_at: Optional[datetime] = Field(default_factory=datetime.utcnow) 
    updated_at: Optional[datetime] = Field(default_factory=datetime.utcnow) 


    @staticmethod
    def get_index(cls) -> str:
        return [ 
            {
                "name": "asset_project_id_index",
                "fields": [("asset_project_id", 1)],
                "unique": False,
            }
            ,
            {
                "name": "asset_name_index",
                "fields": [("asset_name", 1)],
                "unique": True,
            }
        ]   

    class Config:
        allow_population_by_field_name = True
        arbitrary_types_allowed = True  
