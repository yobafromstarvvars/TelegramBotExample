#
# Module: views
#
# Description: views
#

import os
from pathlib import Path
from anyio import open_file, run

async def get_template(filename, data, ext="html"):
    if ext not in ["html", "md"]:
        raise ValueError("Invalid parse mode")

    ext_to_dir = {
        "html": "html",
        "md": "markdown"
    }

    full_name = Path(Path(__file__).parent, ext_to_dir[ext], f"{filename}.{ext}")
    async with await open_file(full_name, encoding="utf-8") as f:
        contents = await f.read()

    return contents.format(**data)

