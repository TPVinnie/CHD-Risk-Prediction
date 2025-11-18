"""
PostgreSQL ETL Script for NHIS 2024 Adult Survey Data
Author: [Your Name]
Date: October 2025

This script loads the CDC NHIS 2024 adult survey data into PostgreSQL
with appropriate data types, indexing, and optimization.
"""
# Import libs
import pandas as pd
import numpy as np
from sqlalchemy import create_engine, text, MetaData, Table, Column
from sqlalchemy import Integer, Float, String, Boolean, DateTime
from sqlalchemy.dialects.postgresql import SMALLINT, VARCHAR
import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT
import logging
from datetime import datetime
import sys

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('etl_log.txt'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

class NHISDataLoader:
    """ETL pipeline for NHIS 2024 data into PostgreSQL"""
    
    def __init__(self, db_config):
        """
        Initialize database connection parameters
        
        Args:
            db_config (dict): Database configuration with keys:
                - host, port, database, user, password
        """
        self.db_config = db_config
        self.engine = None
        self.csv_path = 'data/adult_24.csv'
        
    def create_database(self):
        """Create database if it doesn't exist"""
        try:
            # Connect to default postgres database
            conn = psycopg2.connect(
                host=self.db_config['host'],
                port=self.db_config['port'],
                user=self.db_config['user'],
                password=self.db_config['password'],
                database='postgres'
            )
            conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
            cursor = conn.cursor()
            
            # Create database
            db_name = self.db_config['database']
            cursor.execute(f"SELECT 1 FROM pg_database WHERE datname = '{db_name}'")
            exists = cursor.fetchone()
            
            if not exists:
                cursor.execute(f'CREATE DATABASE {db_name}')
                logger.info(f"Database '{db_name}' created successfully")
            else:
                logger.info(f"Database '{db_name}' already exists")
            
            cursor.close()
            conn.close()
            
        except Exception as e:
            logger.error(f"Error creating database: {str(e)}")
            raise
    
    def create_engine_connection(self):
        """Create SQLAlchemy engine"""
        try:
            connection_string = (
                f"postgresql://{self.db_config['user']}:"
                f"{self.db_config['password']}@"
                f"{self.db_config['host']}:"
                f"{self.db_config['port']}/"
                f"{self.db_config['database']}"
            )
            self.engine = create_engine(
                connection_string, 
                echo=False,
                pool_pre_ping=True,  # Test connections before using
                pool_size=10,
                max_overflow=20
            )
            
            # Test the connection
            with self.engine.connect() as conn:
                conn.execute(text("SELECT 1"))
            
            logger.info("Database engine created successfully")
        except Exception as e:
            logger.error(f"Error creating engine: {str(e)}")
            raise
    
    def load_and_inspect_data(self):
        """Load CSV and inspect data types"""
        try:
            logger.info(f"Loading data from {self.csv_path}")
            
            # Load with pandas, inferring types
            df = pd.read_csv(self.csv_path, low_memory=False)
            
            logger.info(f"Data loaded: {df.shape[0]} rows, {df.shape[1]} columns")
            logger.info(f"Memory usage: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
            
            return df
            
        except Exception as e:
            logger.error(f"Error loading data: {str(e)}")
            raise
    
    def optimize_dtypes(self, df):
        """Optimize data types to reduce memory and improve query performance"""
        logger.info("Optimizing data types...")
        
        df_optimized = df.copy()
        
        for col in df_optimized.columns:
            col_type = df_optimized[col].dtype
            
            # Convert numeric columns to smaller types where possible
            if col_type in ['int64', 'int32']:
                c_min = df_optimized[col].min()
                c_max = df_optimized[col].max()
                
                # Check for missing values coded as negative numbers
                if c_min >= 0:
                    if c_max < 255:
                        df_optimized[col] = df_optimized[col].astype('uint8')
                    elif c_max < 65535:
                        df_optimized[col] = df_optimized[col].astype('uint16')
                    elif c_max < 4294967295:
                        df_optimized[col] = df_optimized[col].astype('uint32')
                else:
                    if c_min > -128 and c_max < 127:
                        df_optimized[col] = df_optimized[col].astype('int8')
                    elif c_min > -32768 and c_max < 32767:
                        df_optimized[col] = df_optimized[col].astype('int16')
                    elif c_min > -2147483648 and c_max < 2147483647:
                        df_optimized[col] = df_optimized[col].astype('int32')
            
            # Convert float columns
            elif col_type == 'float64':
                df_optimized[col] = df_optimized[col].astype('float32')
            
            # Convert object columns to category if cardinality is low
            elif col_type == 'object':
                num_unique = df_optimized[col].nunique()
                num_total = len(df_optimized[col])
                if num_unique / num_total < 0.5:  # If less than 50% unique
                    df_optimized[col] = df_optimized[col].astype('category')
        
        logger.info(f"Optimized memory usage: {df_optimized.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
        
        return df_optimized
    
    def create_tables(self, df):
        """Create tables with appropriate schemas"""
        logger.info("Creating database tables...")
        
        try:
            # Drop table if exists
            with self.engine.connect() as conn:
                conn.execute(text("DROP TABLE IF EXISTS nhis_adult_2024 CASCADE"))
                conn.commit()
                logger.info("Dropped existing table if present")
            
            # Write data to PostgreSQL with progress indication
            logger.info(f"Loading {len(df)} rows into PostgreSQL (this may take 2-5 minutes)...")
            
            # Use smaller chunk size for better progress feedback
            chunksize = 5000
            total_chunks = (len(df) // chunksize) + 1
            
            for i, chunk_start in enumerate(range(0, len(df), chunksize)):
                chunk_end = min(chunk_start + chunksize, len(df))
                chunk = df.iloc[chunk_start:chunk_end]
                
                if i == 0:
                    # First chunk creates the table
                    chunk.to_sql(
                        'nhis_adult_2024',
                        self.engine,
                        if_exists='replace',
                        index=False,
                        method='multi'
                    )
                else:
                    # Subsequent chunks append
                    chunk.to_sql(
                        'nhis_adult_2024',
                        self.engine,
                        if_exists='append',
                        index=False,
                        method='multi'
                    )
                
                # Progress update
                progress = ((i + 1) / total_chunks) * 100
                logger.info(f"Progress: {progress:.1f}% ({chunk_end}/{len(df)} rows)")
            
            logger.info("Data loaded into nhis_adult_2024 table")
            
        except Exception as e:
            logger.error(f"Error creating tables: {str(e)}")
            raise
    
    def create_indexes(self):
        """Create indexes for efficient querying"""
        logger.info("Creating indexes...")
        
        indexes = [
            # Primary identifier indexes (with quotes for uppercase)
            'CREATE INDEX IF NOT EXISTS idx_hhx ON nhis_adult_2024("HHX")',
            'CREATE INDEX IF NOT EXISTS idx_fmx ON nhis_adult_2024("FMX")',
            
            # Target variable index (CHDEV_A - Coronary Heart Disease)
            'CREATE INDEX IF NOT EXISTS idx_chdev_a ON nhis_adult_2024("CHDEV_A")',
            
            # Common demographic indexes
            'CREATE INDEX IF NOT EXISTS idx_age ON nhis_adult_2024("AGEP_A")',
            'CREATE INDEX IF NOT EXISTS idx_sex ON nhis_adult_2024("SEX_A")',
            'CREATE INDEX IF NOT EXISTS idx_region ON nhis_adult_2024("REGION")',
            
            # Health status indexes
            'CREATE INDEX IF NOT EXISTS idx_health_status ON nhis_adult_2024("PHSTAT_A")',
            
            # Chronic condition indexes for analysis
            'CREATE INDEX IF NOT EXISTS idx_diabetes ON nhis_adult_2024("DIBEV_A")',
            'CREATE INDEX IF NOT EXISTS idx_hypertension ON nhis_adult_2024("HYPEV_A")',
            
            # Composite indexes for common queries
            'CREATE INDEX IF NOT EXISTS idx_age_sex ON nhis_adult_2024("AGEP_A", "SEX_A")',
            'CREATE INDEX IF NOT EXISTS idx_region_age ON nhis_adult_2024("REGION", "AGEP_A")'
        ]
        
        success_count = 0
        try:
            with self.engine.connect() as conn:
                for idx_query in indexes:
                    try:
                        conn.execute(text(idx_query))
                        conn.commit()
                        success_count += 1
                    except Exception as e:
                        logger.warning(f"Index creation skipped: {str(e)}")
            
            logger.info(f"Successfully created {success_count} indexes")
            
        except Exception as e:
            logger.error(f"Error creating indexes: {str(e)}")
            raise
    
    def create_summary_statistics_table(self):
        """Create a summary statistics table for quick access"""
        logger.info("Creating summary statistics table...")
        
        query = """
        CREATE TABLE IF NOT EXISTS data_summary AS
        SELECT 
            'nhis_adult_2024' as table_name,
            COUNT(*) as total_records,
            COUNT(DISTINCT "HHX") as unique_households,
            CURRENT_TIMESTAMP as last_updated
        FROM nhis_adult_2024;
        """
        
        try:
            with self.engine.connect() as conn:
                conn.execute(text(query))
                conn.commit()
            logger.info("Summary statistics table created")
        except Exception as e:
            logger.warning(f"Could not create summary table: {str(e)}")
    
    def validate_data(self):
        """Validate data quality and completeness"""
        logger.info("Validating data...")
        
        validation_queries = {
            'total_records': "SELECT COUNT(*) FROM nhis_adult_2024",
            'null_check_target': 'SELECT COUNT(*) FROM nhis_adult_2024 WHERE "CHDEV_A" IS NULL',
            'unique_households': 'SELECT COUNT(DISTINCT "HHX") FROM nhis_adult_2024'
        }
        
        results = {}
        try:
            with self.engine.connect() as conn:
                for check_name, query in validation_queries.items():
                    try:
                        result = conn.execute(text(query))
                        results[check_name] = result.fetchone()[0]
                    except Exception as e:
                        results[check_name] = f"Error: {str(e)}"
            
            logger.info("Validation Results:")
            for key, value in results.items():
                logger.info(f"  {key}: {value}")
            
            return results
            
        except Exception as e:
            logger.error(f"Error during validation: {str(e)}")
            raise
    
    def run_etl(self):
        """Execute the complete ETL pipeline"""
        start_time = datetime.now()
        logger.info("="*60)
        logger.info("Starting NHIS 2024 ETL Pipeline")
        logger.info("="*60)
        
        try:
            # Step 1: Create database
            self.create_database()
            
            # Step 2: Create engine
            self.create_engine_connection()
            
            # Step 3: Load data
            df = self.load_and_inspect_data()
            
            # Step 4: Optimize data types
            df_optimized = self.optimize_dtypes(df)
            
            # Step 5: Create tables
            self.create_tables(df_optimized)
            
            # Step 6: Create indexes
            self.create_indexes()
            
            # Step 7: Create summary statistics
            self.create_summary_statistics_table()
            
            # Step 8: Validate
            validation_results = self.validate_data()
            
            end_time = datetime.now()
            duration = (end_time - start_time).total_seconds()
            
            logger.info("="*60)
            logger.info(f"ETL Pipeline Completed Successfully in {duration:.2f} seconds")
            logger.info("="*60)
            
            return True
            
        except Exception as e:
            logger.error(f"ETL Pipeline Failed: {str(e)}")
            return False


def main():
    """Main execution function"""
    
    # Database configuration
    db_config = {
        'host': 'localhost',
        'port': '5432',
        'database': 'nhis_2024',
        'user': 'postgres',
        'password': '0000'  # Update with your password
    }
    
    # Initialize and run ETL
    loader = NHISDataLoader(db_config)
    success = loader.run_etl()
    
    if success:
        print("\n✓ ETL completed successfully!")
        print("✓ Data is now ready for analysis")
        print("\nNext steps:")
        print("  1. Run SQL queries for EDA")
        print("  2. Execute modeling notebook")
    else:
        print("\n✗ ETL failed. Check logs for details.")
        sys.exit(1)


if __name__ == "__main__":
    main()
