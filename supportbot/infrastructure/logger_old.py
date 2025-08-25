#
# File contains LOG_VARS, logging setup and saving log files code
#

import logging
import os
from pathlib import Path
from datetime import datetime
import pprint
import time

from config import env

LOG_LIMIT = 2
log_dir_name = "logs"  # name of a base dir for all logs
log_full_dir = Path(env("WORKING_DIRECTORY"), log_dir_name)  # full path for the base log dir
log_current_dir_name = datetime.now().strftime("%Y.%m.%d_%H-%M-%S")  # name of a dir that will contain all logs per run
log_full_current_dir = Path(log_full_dir, log_current_dir_name)  # full path to the current log directory
log_full_name = Path(log_full_current_dir, ".log")  # full name of a log file with logs from the module logging
DO_NOT_DELETE_LOGS = set([
    "2024.12.17_19-29-14",
    "2024.12.17_19-29-45",
    "2024.12.17_19-31-13",
    "2024.12.18_17-10-12",
])

def write_logs(log_vars, directory=log_full_current_dir):
    # A list of log_vars keys that we also need to save to log_dir_name (not to log_dir_name/current_time) with append mode
    # We need this to track info among all runs, not only the current one
    global_save = [
        "excluded_product_names"
    ]

    # Build content for __init__.py and save log vars to files
    init_file = ""
    for name, data in log_vars.items():
        # data[0] - description
        # data[1] - values

        # (save current run vars)
        with open(Path(directory, f"{name}.py"), "w", encoding="utf-8") as f:
            f.write(f"{name} = " + pprint.pformat(data))
        # (save global vars) Also save the log var to log_full_current_dir if specified
        if name in global_save:
            with open(Path(log_full_dir, f"{name}.py"), "a", encoding="utf-8") as f:
                f.write("\n\n" +
                        "=" * 30 +
                        "\n\n"
                        f"{name} = " + pprint.pformat(data))

        # Create a comment to add after the import line
        comment_text = ""
        # Check the type to decide what to print alongside the import (generate comment)
        # If the data[1] (values) is too long, we don't want to print it to avoid cluttering
        if type(data[1]) is list or type(data[1]) is dict:
            comment_text += f"{len(data[1])} items"
        else:
            comment_text += str(data[1])
        if comment_text:
            comment_text += ", "
        comment_text += data[0]

        # Add the log_vars, that were just saved, to the __init__.py to be able to access them all with no problem
        init_file += f"from .{name} import {name}  # {comment_text}\n"

    # Create __init__
    with open(Path(directory, "__init__.py"), "w", encoding="utf-8") as f:
        file_description = "#"
        file_description += "\n# This file was automatically generated while saving log vars"
        file_description += "\n# The code that processes saving files can be found in logger.py in WORKING_DIRECTORY"
        file_description += "\n#"
        file_description += "\n\n"
        f.write(file_description)
        f.write(init_file)

def add_logging_level(level_name, level_num, method_name=None):
    """
    Comprehensively adds a new logging level to the `logging` module and the
    currently configured logging class.

    `level_name` becomes an attribute of the `logging` module with the value
    `level_num`. `method_name` becomes a convenience method for both `logging`
    itself and the class returned by `logging.getLoggerClass()` (usually just
    `logging.Logger`). If `method_name` is not specified, `level_name.lower()` is
    used.

    To avoid accidental clobberings of existing attributes, this method will
    raise an `AttributeError` if the level name is already an attribute of the
    `logging` module or if the method name is already present
    """
    if not method_name:
        method_name = level_name.lower()

    if hasattr(logging, level_name):
       raise AttributeError('{} already defined in logging module'.format(level_name))
    if hasattr(logging, method_name):
       raise AttributeError('{} already defined in logging module'.format(method_name))
    if hasattr(logging.getLoggerClass(), method_name):
       raise AttributeError('{} already defined in logger class'.format(method_name))

    # This method was inspired by the answers to Stack Overflow post
    # http://stackoverflow.com/q/2183233/2988730, especially
    # http://stackoverflow.com/a/13638084/2988730
    def log_for_level(self, message, *args, **kwargs):
        if self.isEnabledFor(level_num):
            self._log(level_num, message, args, **kwargs)

    def log_to_root(message, *args, **kwargs):
        logging.log(level_num, message, *args, **kwargs)

    logging.addLevelName(level_num, level_name)
    setattr(logging, level_name, level_num)
    setattr(logging.getLoggerClass(), method_name, log_for_level)
    setattr(logging, method_name, log_to_root)


# ========================================= #
# =========== DIR HANDLING ================ #
# ========================================= #

# Create base log dir if it doesn't exist
if not log_full_dir.exists():
    os.mkdir(log_full_dir)

os.mkdir(Path(log_full_dir, log_current_dir_name))  # create a dir for the current run

def delete_logs(max_logs=20):
    """
    Clean up logs/ before running parser
    :return:
    """
    # # Get .log files
    # logs_to_delete = sorted([file for file in Path(Path.cwd(), "logs").glob("*.log")])[max_logs:]
    # Get log directories
    max_logs = 0 if max_logs is None else max_logs  # include all logs if there is no limit

    # Get a list of dirs that we need to delete
    # First we get all dirs in the logs folder that is not excluded in DO_NOT_DELETE_LOGS
    log_dirs_to_delete = []
    for d in log_full_dir.glob(f"*/"):
        if d.name not in DO_NOT_DELETE_LOGS:
            log_dirs_to_delete.append(d)
    # Then we sort it (it works because the names are datetime) and get the slice based on LOG_LIMIT

    log_dirs_to_delete = sorted(log_dirs_to_delete)[max_logs:]
    # for log in logs_to_delete:
    #     try:
    #         log.unlink(missing_ok=True)
    #     except PermissionError as e:
    #         print("x File was not deleted: " + str(e))

    # Delete all logs that we received for deletion
    for log_dir in log_dirs_to_delete:
        try:
            # First delete all files in the dir
            for file in os.listdir(log_dir):
                os.unlink(Path(log_dir, file))
            # Then delete the now empty dir
            log_dir.rmdir()
        except PermissionError as e:
            logging.error("x Directory was not deleted: " + str(e))

# ========================================= #
# ============== LOG SETUP ================ #
# ========================================= #

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s | %(filename)s:%(name)s:%(lineno)i:%(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(log_full_name),
        logging.StreamHandler()
    ]
)

# Adding custom logging levels
# logging.*** + 1 - level sort
# custom level sort should be more than the original so that we can disable the original and see only the custom one
add_logging_level("DEBUG_PARSER", logging.DEBUG + 1, "debug_parser")
add_logging_level("INFO_PARSER", logging.INFO + 1, "info_parser")
add_logging_level("CRITICAL_PARSER", logging.CRITICAL + 1, "critical_parser")
add_logging_level("DEBUG_DB", logging.DEBUG + 2, "debug_db")
add_logging_level("ERROR_DB", logging.ERROR + 2, "error_db")
add_logging_level("INFO_DB", logging.INFO + 2, "info_db")

# Program stats to track the progress such as how many times something happened
# It can be modified anywhere in the program
# key: id, value: ("description", values)
LOG_VARS = {
    # Time logging
    "time_tracking": ("How much time an action take time", {
        "start_time": time.time(),
        "image_uploads": {
            # "image url or name": img_upload_time
        },
    }),
    # Other
    "lot_link_not_found": ("When parsing a lot element from a page with lots, the lot link was not found", []),
    "lots_not_found": ("When locating a wrapper with lots, it didn't include lot elements", []),
    "lot_page_not_found": ("Failed to fetch lot page with all the data", []),
    "lot_failed_to_parse": ("Something went wrong and a lot could be parsed", []),
}

def get_runtime():
    return time.time() - LOG_VARS["time_tracking"][1]["start_time"]

