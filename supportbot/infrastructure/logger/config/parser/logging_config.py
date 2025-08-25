import logging.config
import json
from supportbot.common.config.models.paths import Paths

logger = logging.getLogger(__name__)


def setup_logging(paths: Paths):
    try:
        with paths.logging_config_file.open("r") as f_in:
            logging_config = json.load(f_in)
        logging.config.dictConfig(logging_config)
        logger.info("Logging configured successfully")
    except IOError:
        logging.basicConfig(level=logging.DEBUG)
        logger.warning("Logging config file not found, using basic config")