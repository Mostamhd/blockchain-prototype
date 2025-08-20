import json
import logging
import os
from datetime import datetime
from typing import Any, Dict, Optional

from pythonjsonlogger import jsonlogger


class CustomJsonFormatter(jsonlogger.JsonFormatter):
    """Custom JSON formatter for logging with additional fields."""

    def add_fields(
        self, 
        log_record: Dict[str, Any], 
        record: logging.LogRecord, 
        message_dict: Dict[str, Any]
    ) -> None:
        """
        Add custom fields to the log record.
        
        Args:
            log_record: The log record dictionary to modify.
            record: The original log record.
            message_dict: The message dictionary.
        """
        super().add_fields(log_record, record, message_dict)
        
        if not log_record.get("timestamp"):
            now = datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%S.%fZ")
            log_record["timestamp"] = now
            
        if log_record.get("level"):
            log_record["level"] = log_record["level"].upper()
        else:
            log_record["level"] = record.levelname

        log_record.pop("color_message", None)
        
        if "http" in record.__dict__:
            log_record["http"] = record.__dict__["http"]


def json_translate(obj: Any) -> Dict[str, Any]:
    """
    Translate objects to JSON-serializable format.
    
    This function is used to convert complex objects into a JSON-serializable
    format for logging purposes.
    
    """
    try:
        from ..p2p.p2p_communication import SocketCommunication

        if isinstance(obj, SocketCommunication):
            return {
                "type": "SocketCommunication",
                "ip": obj.socket_connector.ip,
                "port": obj.socket_connector.port,
            }
    except ImportError:
        # Handle case where the import might fail
        pass
        
    # For any other object, try to get a string representation
    return {
        "type": type(obj).__name__,
        "repr": str(obj)
    }


# Configure the root logger
logger = logging.root
logger.setLevel(logging.INFO)

# Create and configure the log handler
logHandler = logging.StreamHandler()

# Get log format from environment variable or use default
log_format = os.environ.get(
    "LOG_FORMAT", 
    "%(timestamp)s %(level)s %(name)s %(message)s"
)

formatter = CustomJsonFormatter(
    log_format,
    json_default=json_translate,
    json_encoder=json.JSONEncoder
)

logHandler.setFormatter(formatter)
logger.addHandler(logHandler)

logging.getLogger("uvicorn.access").disabled = True

logging.getLogger("uvicorn.error").setLevel(logging.WARNING)