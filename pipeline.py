
import asyncio
import csv
import hashlib
import logging
import os
import time
from datetime import datetime, timezone
from pathlib import Path

logger = logging.getLogger(__name__)

REPORT_DIR = Path("reports")
REPORT_DIR.mkdir(exist_ok=True)

pipeline_lock = asyncio.Lock()


async def run_pipeline(progress_callback=None):
    """
    Run a safe demonstration pipeline.
    Creates a CSV report and SHA-256 receipt.
    """

    if pipeline_lock.locked():
        raise RuntimeError("Pipeline is already running.")

    async with pipeline_lock:
        start_time = time.perf_counter()

        try:
            if progress_callback:
                await progress_callback("Pipeline started...")

            # Demonstration records
            records = [
                {"record_id": 1, "name": "Sample Alpha", "status": "clean"},
                {"record_id": 2, "name": "Sample Beta", "status": "clean"},
                {"record_id": 3, "name": "Sample Gamma", "status": "quarantined"},
                {"record_id": 4, "name": "Sample Delta", "status": "clean"},
                {"record_id": 5, "name": "Sample Epsilon", "status": "clean"},
            ]

            await asyncio.sleep(1)

            if progress_callback:
                await progress_callback("Processing demonstration records...")

            timestamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
            report_path = REPORT_DIR / f"pipeline_report_{timestamp}.csv"

            with report_path.open(
                "w", newline="", encoding="utf-8"
            ) as csv_file:
                writer = csv.DictWriter(
                    csv_file,
                    fieldnames=["record_id", "name", "status"]
                )
                writer.writeheader()
                writer.writerows(records)

            # Generate SHA-256 checksum
            sha256 = hashlib.sha256(
                report_path.read_bytes()
            ).hexdigest()

            duration = round(time.perf_counter() - start_time, 2)
            total_records = len(records)
            quarantined_count = sum(
                1 for record in records
                if record["status"] == "quarantined"
            )

            result = {
                "report_path": str(report_path),
                "total_records": total_records,
                "duration": duration,
                "quarantined_count": quarantined_count,
                "sha256": sha256,
            }

            logger.info("Pipeline completed: %s", result)

            if progress_callback:
                await progress_callback("Pipeline completed successfully.")

            return result

        except Exception:
            logger.exception("Pipeline failed.")
            raise
