from .BaseDataModel import BaseDataModel    
from .db_schemes import  Asset, project
from .enums.DataBaseEnums import DataBaseEnums
from typing import Optional
from bson import ObjectId  # pyright: ignore[reportMissingImports]



class AssetsModel(BaseDataModel):
    def __init__(self, db_client):
        super().__init__(db_client) 
        self.collection_name = DataBaseEnums.ASSETS.value 

    @classmethod
    async def create_instance(cls, db_client):
        """
        Create an instance of the AssetsModel class.

        Args:
            db_client: The database client to be used for database operations.

        Returns:
            AssetsModel: An instance of the AssetsModel class.
        """
        instance = cls(db_client)
        await instance.initialize_collection(db_client)
        return instance   

    async def initialize_collection(self, db_client):
        """
        Initialize the collection by creating indexes.

        This method creates the necessary indexes for the collection based on the defined schema.
        It should be called during the initialization of the AssetsModel instance.

        Returns:
            None
        """
        # Create indexes for the collection based on the defined schema
        await self.create_indexes(Asset.Asset.get_index())  




    def create_asset(self, Assets_data: dict) -> dict:
        """
        Create a new asset in the database.

        Args:
            Assets_data (dict): A dictionary containing asset details.

        Returns:
            dict: The created asset data.
        """
        # Validate and serialize the project data using ProjectDBScheme
        Assets = Assets.Assets(**Assets_data)
        serialized_asset = Assets.dict(by_alias=True)

        # Insert the serialized project into the database
        result = self.db_client[self.collection_name].insert_one(serialized_asset)
        
        # Return the created project data with the generated ID
        return {**serialized_asset, "_id": str(result.inserted_id)}   

    def get_asset_or_create_one(self, Assets_data: dict) -> dict:
        """
        Get an existing asset or create a new one if it doesn't exist.

        Args:
            Assets_data (dict): A dictionary containing asset details.

        Returns:
            dict: The project data.
        """
        # Check if the project already exists
        existing_asset = self.db_client[self.collection_name].find_one({"name": Assets_data["name"]})
        if existing_asset:
            return existing_asset

        # If the project doesn't exist, create a new one
        return self.create_asset(Assets_data) 
    

    async def get_all_assets(self, asset_id: str) -> list:
        """
        Get all assets for a specific project.

        Args:
            asset_id (str): The ID of the project.

        Returns:
            list: A list of all assets for the specified project.
        """
        return await self.get_all_documents({"asset_id": asset_id}, self.collection_name)     
    
