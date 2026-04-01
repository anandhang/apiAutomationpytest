"""Database utilities for test framework."""

from sqlalchemy import create_engine, inspect
from sqlalchemy.orm import sessionmaker, Session
from typing import Optional, List, Dict, Any
from loguru import logger
import pymongo
from config.settings import get_settings


class DatabaseConnector:
    """Database connector for relational databases."""
    
    def __init__(self, connection_string: str):
        """Initialize database connector.
        
        Args:
            connection_string: SQLAlchemy connection string
        """
        self.engine = create_engine(connection_string, echo=False)
        self.SessionLocal = sessionmaker(bind=self.engine)
        logger.info(f"Database connection established: {connection_string.split('@')[1] if '@' in connection_string else connection_string}")
    
    def get_session(self) -> Session:
        """Get database session."""
        return self.SessionLocal()
    
    def execute_query(self, query: str) -> List[Dict[str, Any]]:
        """Execute raw SQL query."""
        session = self.get_session()
        try:
            result = session.execute(query)
            return [dict(row._mapping) for row in result.fetchall()]
        finally:
            session.close()
    
    def get_tables(self) -> List[str]:
        """Get list of all tables in database."""
        inspector = inspect(self.engine)
        return inspector.get_table_names()
    
    def table_exists(self, table_name: str) -> bool:
        """Check if table exists."""
        inspector = inspect(self.engine)
        return table_name in inspector.get_table_names()
    
    def get_table_data(self, table_name: str, limit: int = 100) -> List[Dict[str, Any]]:
        """Get data from table."""
        if not self.table_exists(table_name):
            raise ValueError(f"Table {table_name} does not exist")
        
        query = f"SELECT * FROM {table_name} LIMIT {limit}"
        return self.execute_query(query)
    
    def close(self):
        """Close database connection."""
        self.engine.dispose()


class MongoDBConnector:
    """MongoDB connector for NoSQL operations."""
    
    def __init__(self, connection_string: str, db_name: str):
        """Initialize MongoDB connector.
        
        Args:
            connection_string: MongoDB connection string
            db_name: Database name
        """
        self.client = pymongo.MongoClient(connection_string)
        self.db = self.client[db_name]
        logger.info(f"MongoDB connection established: {db_name}")
    
    def get_collection(self, collection_name: str):
        """Get collection."""
        return self.db[collection_name]
    
    def insert_one(self, collection_name: str, document: Dict[str, Any]):
        """Insert single document."""
        collection = self.get_collection(collection_name)
        return collection.insert_one(document)
    
    def insert_many(self, collection_name: str, documents: List[Dict[str, Any]]):
        """Insert multiple documents."""
        collection = self.get_collection(collection_name)
        return collection.insert_many(documents)
    
    def find_one(self, collection_name: str, query: Dict[str, Any]):
        """Find single document."""
        collection = self.get_collection(collection_name)
        return collection.find_one(query)
    
    def find_all(self, collection_name: str, query: Dict[str, Any] = None, limit: int = 100):
        """Find multiple documents."""
        collection = self.get_collection(collection_name)
        return list(collection.find(query or {}).limit(limit))
    
    def update_one(self, collection_name: str, query: Dict[str, Any], update: Dict[str, Any]):
        """Update single document."""
        collection = self.get_collection(collection_name)
        return collection.update_one(query, {"$set": update})
    
    def delete_one(self, collection_name: str, query: Dict[str, Any]):
        """Delete single document."""
        collection = self.get_collection(collection_name)
        return collection.delete_one(query)
    
    def drop_collection(self, collection_name: str):
        """Drop collection."""
        self.db.drop_collection(collection_name)
    
    def close(self):
        """Close MongoDB connection."""
        self.client.close()


def get_db_connector() -> DatabaseConnector:
    """Get database connector instance."""
    settings = get_settings()
    return DatabaseConnector(settings.db_connection_string)
