import json
from urllib.parse import urlsplit

PREFIX = "OCOTE_RICH_V1:"
KINDS = {"paragraph", "heading", "bullet", "number"}


def validate_description(value):
    if not isinstance(value, str) or len(value) > 10000:
        raise ValueError("Description exceeds the existing 10000 character limit")
    if not value.startswith(PREFIX):
        return value
    try:
        document = json.loads(value[len(PREFIX):])
        if set(document) != {"blocks"} or not isinstance(document["blocks"], list):
            raise ValueError()
        if not 1 <= len(document["blocks"]) <= 200:
            raise ValueError()
        total = 0
        for block in document["blocks"]:
            if set(block) != {"kind", "runs"} or block["kind"] not in KINDS:
                raise ValueError()
            if not isinstance(block["runs"], list) or not 1 <= len(block["runs"]) <= 200:
                raise ValueError()
            for run in block["runs"]:
                total += 1
                if (total > 500 or set(run) - {"text", "bold", "italic", "href"}
                        or not isinstance(run.get("text"), str)):
                    raise ValueError()
                for mark in ("bold", "italic"):
                    if mark in run and type(run[mark]) is not bool:
                        raise ValueError()
                if "href" in run:
                    href = run["href"]
                    if not isinstance(href, str) or len(href) > 2048:
                        raise ValueError()
                    address = urlsplit(href)
                    if (address.scheme != "https" or not address.hostname
                            or address.username is not None or address.password is not None
                            or any(ord(char) <= 32 for char in href) or "\\" in href):
                        raise ValueError()
        return PREFIX + json.dumps(document, ensure_ascii=False, separators=(",", ":"))
    except (ValueError, TypeError, KeyError, AttributeError, RecursionError):
        raise ValueError("Invalid safe rich-text document") from None