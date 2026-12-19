
from extraction.extract import extract_data
from transformation.transform import transform_data
from loading.load import load_data

from incremental_load import (
    read_watermark,
    filter_updated_records,
    update_watermark
)

from customer_error import (
    ExtractionError,
    TransformationError,
    LoadingError
)

from logger_config import logger


def main():

    logger.info("ETL PIPELINE STARTED")

    # 1. EXTRACTION
    try:
        extracted_data = extract_data()
        logger.info("EXTRACTION SUCCESSFUL | Records: %d", len(extracted_data))

    except Exception as error:
        logger.exception("EXTRACTION FAILED: %s", error)
        return

    # 2. READ WATERMARK
    try:
        last_run = read_watermark()
        logger.info("Previous watermark: %s", last_run)

    except Exception as error:
        logger.exception("WATERMARK READ FAILED: %s", error)
        return

    # 3. FILTER UPDATED RECORDS
    try:
        updated_records = filter_updated_records(
            extracted_data, last_run
        )

        logger.info(
            "NEW OR UPDATED RECORDS: %d",
            len(updated_records)
        )

    except Exception as error:
        logger.exception("INCREMENTAL FILTER FAILED: %s", error)
        return

    if not updated_records:
        logger.info("NO NEW OR UPDATED RECORDS FOUND")
        logger.info("ETL PIPELINE COMPLETED")
        return

    # 4. TRANSFORMATION
    try:
        transformed_data = transform_data(updated_records)

        logger.info(
            "TRANSFORMATION SUCCESSFUL | Records: %d",
            len(transformed_data)
        )

    except Exception as error:
        logger.exception("TRANSFORMATION FAILED: %s", error)
        return

    # 5. LOADING
    try:
        load_data(transformed_data)
        logger.info("LOADING SUCCESSFUL")

    except LoadingError as error:
        logger.exception("LOADING FAILED: %s", error)
        return

    except Exception as error:
        logger.exception("UNEXPECTED LOADING ERROR: %s", error)
        return

    # 6. UPDATE WATERMARK
    try:
        update_watermark(updated_records)

    except Exception as error:
        logger.exception("WATERMARK UPDATE FAILED: %s", error)
        return

    logger.info("ETL PIPELINE COMPLETED SUCCESSFULLY")


if __name__ == "__main__":
    main()
