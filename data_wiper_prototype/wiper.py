import os
import shutil
import random
import string
from typing import Callable, Optional
from logger import wipe_logger
try:
    import win32api
    import win32con
    WIN32_AVAILABLE = True
except ImportError:
    WIN32_AVAILABLE = False
    print("Warning: pywin32 not available. Hidden area wiping disabled.")

class SecureWiper:
    def __init__(self, passes: int = 3):
        self.passes = passes

    def wipe_file(self, file_path: str, progress_callback: Optional[Callable[[float], None]] = None) -> bool:
        """Securely wipe a single file using multiple overwrite passes."""
        wipe_logger.log_wipe_start(file_path, f"{self.passes} passes")

        if not os.path.isfile(file_path):
            wipe_logger.log_error(f"File does not exist: {file_path}")
            return False

        file_size = os.path.getsize(file_path)
        if file_size == 0:
            wipe_logger.log_wipe_complete(file_path, True)
            return True

        try:
            with open(file_path, 'rb+') as f:
                for pass_num in range(self.passes):
                    f.seek(0)
                    if progress_callback:
                        progress_callback((pass_num / self.passes) * 0.5)  # 50% for overwrites

                    # Generate overwrite data
                    if pass_num == 0:
                        data = b'\x00' * 1024  # All zeros
                    elif pass_num == 1:
                        data = b'\xFF' * 1024  # All ones
                    else:
                        data = os.urandom(1024)  # Random

                    written = 0
                    while written < file_size:
                        chunk_size = min(1024, file_size - written)
                        f.write(data[:chunk_size])
                        written += chunk_size
                        if progress_callback:
                            progress_callback(0.5 + (written / file_size) * 0.5 / self.passes)

                f.flush()
                os.fsync(f.fileno())

            # Finally, delete the file
            os.remove(file_path)
            if progress_callback:
                progress_callback(1.0)
            wipe_logger.log_wipe_complete(file_path, True)
            return True
        except Exception as e:
            wipe_logger.log_error(f"Error wiping file {file_path}", e)
            return False

    def wipe_directory(self, dir_path: str, progress_callback: Optional[Callable[[float], None]] = None) -> bool:
        """Recursively wipe all files in a directory."""
        wipe_logger.log_wipe_start(dir_path, f"{self.passes} passes")

        if not os.path.isdir(dir_path):
            wipe_logger.log_error(f"Directory does not exist: {dir_path}")
            return False

        total_files = sum([len(files) for r, d, files in os.walk(dir_path)])
        wiped_files = 0

        for root, dirs, files in os.walk(dir_path, topdown=False):
            for file in files:
                file_path = os.path.join(root, file)
                if self.wipe_file(file_path):
                    wiped_files += 1
                    if progress_callback:
                        progress_callback(wiped_files / total_files)

            # Remove empty directories
            for dir in dirs:
                try:
                    os.rmdir(os.path.join(root, dir))
                except:
                    pass

        # Remove the root directory
        try:
            os.rmdir(dir_path)
        except:
            pass

        wipe_logger.log_wipe_complete(dir_path, True)
        return True

    def wipe_drive(self, drive_letter: str, progress_callback: Optional[Callable[[float], None]] = None) -> bool:
        """Wipe an entire drive (placeholder - requires admin privileges and careful implementation)."""
        # This is a placeholder. In a real implementation, use win32api or ctypes for low-level access
        # WARNING: This can destroy data permanently. Use with extreme caution.
        wipe_logger.log_error(f"Wiping drive {drive_letter} is not implemented in this prototype for safety reasons.")
        return False

    def wipe_hidden_areas(self, drive_letter: str, progress_callback: Optional[Callable[[float], None]] = None) -> bool:
        """Wipe hidden storage areas like HPA/DCO and SSD sectors."""
        if not WIN32_AVAILABLE:
            wipe_logger.log_error("Hidden area wiping requires pywin32 which is not available.")
            return False

        try:
            # Placeholder implementation
            # In a full implementation, use IOCTL_STORAGE_QUERY_PROPERTY to detect HPA/DCO
            # and IOCTL_ATA_PASS_THROUGH for SSD secure erase
            wipe_logger.log_wipe_start(f"Hidden areas on {drive_letter}", "HPA/DCO/SSD wipe")
            wipe_logger.log_error("Hidden area wiping is a placeholder in this prototype.")
            return False
        except Exception as e:
            wipe_logger.log_error(f"Error wiping hidden areas on {drive_letter}", e)
            return False