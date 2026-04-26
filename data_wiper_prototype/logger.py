import logging
import os
from datetime import datetime

class WipeLogger:
    def __init__(self, log_file: str = "wipe_log.txt"):
        self.log_file = log_file
        self.setup_logger()

    def setup_logger(self):
        # Create logger
        self.logger = logging.getLogger('DataWiper')
        self.logger.setLevel(logging.INFO)

        # Create formatter
        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')

        # File handler
        file_handler = logging.FileHandler(self.log_file)
        file_handler.setFormatter(formatter)
        self.logger.addHandler(file_handler)

        # Console handler
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        self.logger.addHandler(console_handler)

    def log_wipe_start(self, target: str, method: str):
        self.logger.info(f"Wipe operation started - Target: {target}, Method: {method}")

    def log_wipe_progress(self, target: str, progress: float):
        self.logger.info(f"Wipe progress - Target: {target}, Progress: {progress:.2%}")

    def log_wipe_complete(self, target: str, success: bool):
        status = "SUCCESS" if success else "FAILED"
        self.logger.info(f"Wipe operation completed - Target: {target}, Status: {status}")

    def log_certificate_generated(self, cert_type: str, path: str):
        self.logger.info(f"Certificate generated - Type: {cert_type}, Path: {path}")

    def log_error(self, message: str, exception: Exception = None):
        if exception:
            self.logger.error(f"{message} - Exception: {str(exception)}")
        else:
            self.logger.error(message)

# Global logger instance
wipe_logger = WipeLogger()