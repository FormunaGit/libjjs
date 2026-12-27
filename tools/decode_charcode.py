import base64
import json
import sys
from typing import Any

if sys.version_info >= (3, 14):
    from compression import zstd
else:
    from backports import zstd
from rich import print_json


def unpack_embedded_json(value: Any, *, max_depth: int = 10) -> Any:
    if max_depth <= 0:
        return value

    if isinstance(value, str):
        stripped = value.strip()
        if stripped and stripped[0] in "{[":
            try:
                parsed = json.loads(stripped)
            except json.JSONDecodeError:
                return value
            return unpack_embedded_json(parsed, max_depth=max_depth - 1)
        return value

    if isinstance(value, list):
        return [unpack_embedded_json(item, max_depth=max_depth - 1) for item in value]

    if isinstance(value, dict):
        return {
            k: unpack_embedded_json(v, max_depth=max_depth - 1)
            for k, v in value.items()
        }

    return value


raw_code = input("Input Character Code\n~> ").strip()
decompressed = zstd.decompress(base64.b64decode(raw_code))
data = unpack_embedded_json(json.loads(decompressed))

print(json.loads(decompressed))
print_json(data=data)
