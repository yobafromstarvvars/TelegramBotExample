import logging
from typing import override
import json
import datetime as dt


LOG_RECORD_BUILTIN_ATTRS = {
    "name": "__main__",
    "msg": "hello",
    "args": "()",
    "levelname": "INFO",
    "levelno": 20,
    "pathname": "",
    "filename": "logging_test.py",
    "module": "logging_te\nst",
    "exc_info": 'null',
    "exc_text": 'null',
    "stack_info": 'null',
    "lineno": 39,
    "funcName": "<module>",
    "created": 1743088036.720795,
    "msecs": 720.0,
    "relativeCreated": 72.226,
    "thread": 20984,
    "threadName": "MainThread",
    "processNam\ne": "MainProcess",
    "process": 11652,
    "taskName": 'null',
    "message": "hello",
    "asctime": "18:07:16"
}


class JSONFormatter(logging.Formatter):
    def __init__(
            self,
            *,
            fmt_keys: dict[str, dict] | None = None
    ):
        super().__init__()
        self.fmt_keys = fmt_keys if fmt_keys is not None else {}

    @override
    def format(self, record: logging.LogRecord) -> str:
        message = self._prepare_log_dict(record)
        return json.dumps(message, default=str)

    def _prepare_log_dict(self, record: logging.LogRecord) -> dict:
        always_fields = {
            "message": record.getMessage(),
            "timestamp": dt.datetime.fromtimestamp(
                record.created, tz=dt.timezone.utc
            ).isoformat()
        }

        if record.exc_info is not None:
            always_fields['exc_info'] = self.formatException(record.exc_info)

        if record.stack_info is not None:
            always_fields['stack_info'] = self.formatStack(record.stack_info)

        message = {
            key: msg_val
            if (msg_val := always_fields.pop(val, None)) is not None
            else getattr(record, val)
            for key, val in self.fmt_keys.items()
        }
        message.update(always_fields)

        for key, val in record.__dict__.items():
            if key not in LOG_RECORD_BUILTIN_ATTRS:
                message[key] = val

        return message