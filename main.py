from src.extract import extract_data
from src.validate import validate_data
from src.transform import transform_data
from src.load import generate_summary_from_sql
from src.logger import setup_logger
from src.database import initialize_database, insert_data

import logging
import os


def main():
    # Setup logging
    setup_logger()
    logging.info("===== ETL PROCESS STARTED =====")

    file_path = "data/raw_transactions.csv"
    output_path = "output/summary_report.csv"

    # Ensure output folder exists
    os.makedirs("output", exist_ok=True)

    # Step 1: Extract
    df = extract_data(file_path)

    if df is None:
        logging.error("Extraction failed. Process terminated.")
        return

    logging.info("Data extraction completed successfully.")

    # Step 2: Validate (Split into valid & rejected)
    valid_df, rejected_df = validate_data(df)

    logging.info(f"Valid records: {len(valid_df)}")
    logging.info(f"Rejected records: {len(rejected_df)}")

    # Save rejected records for audit
    if not rejected_df.empty:
        rejected_path = "output/rejected_transactions.csv"
        rejected_df.to_csv(rejected_path, index=False)
        logging.warning("Rejected transactions report generated.")

    # Step 3: Transform valid data
    transformed_df = transform_data(valid_df)
    logging.info(f"Transformation complete. Clean records: {len(transformed_df)}")

    # Step 4: Initialize Database
    initialize_database()
    logging.info("Database initialized.")

    # Step 5: Insert into SQL (duplicate-safe)
    insert_data(transformed_df)
    logging.info("Clean data inserted into database.")

    # Step 6: Generate Summary from SQL
    generate_summary_from_sql(output_path)
    logging.info("Summary report generated from SQL.")

    logging.info("===== ETL PROCESS COMPLETED =====")


if __name__ == "__main__":
    main()
