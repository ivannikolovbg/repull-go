#!/usr/bin/env python3
"""
Pre-codegen spec transform: writes the spec oapi-codegen generates from.

    python3 scripts/prepare-spec.py IN OUT

openapi/v1.json stays byte-identical to the live spec (the freshness check
compares it); only the copy handed to oapi-codegen is rewritten.

Rule: an allOf that mixes an array schema with object schemas becomes the
array schema alone. The live spec wraps some list responses whose component is
a top-level array (e.g. BookingPropertyListResponse) in
`allOf: [{$ref: <array>}, {type: object, properties: {importNotice: ...}}]`.
An array cannot carry object properties, and oapi-codegen refuses to merge the
two ("can not merge incompatible types: [array], [object]"), failing the whole
generation. Keeping the array branch generates the same type as before the
wrapper appeared.

Stdlib only. Idempotent.
"""
import json
import sys


def main() -> int:
    if len(sys.argv) != 3:
        print("usage: prepare-spec.py IN OUT", file=sys.stderr)
        return 2
    with open(sys.argv[1], encoding="utf-8") as f:
        spec = json.load(f)
    schemas = spec.get("components", {}).get("schemas", {})

    def resolve(s):
        for _ in range(20):
            if not isinstance(s, dict) or "$ref" not in s:
                break
            s = schemas.get(s["$ref"].rsplit("/", 1)[-1], {})
        return s if isinstance(s, dict) else {}

    count = 0

    def fix(node):
        nonlocal count
        branches = node.get("allOf")
        if not isinstance(branches, list):
            return node
        arrays = [b for b in branches if resolve(b).get("type") == "array"]
        if len(arrays) != 1 or len(branches) == 1:
            return node
        count += 1
        rest = {k: v for k, v in node.items() if k != "allOf"}
        if rest:
            return {**rest, "allOf": arrays}
        return arrays[0]

    def walk(node):
        if isinstance(node, dict):
            for k, v in list(node.items()):
                if isinstance(v, dict):
                    node[k] = fix(v)
                walk(node[k])
        elif isinstance(node, list):
            for i, v in enumerate(node):
                if isinstance(v, dict):
                    node[i] = fix(v)
                walk(node[i])

    walk(spec)
    with open(sys.argv[2], "w", encoding="utf-8") as f:
        json.dump(spec, f, ensure_ascii=False)
    print(f"prepare-spec: {count} array+object allOf schemas reduced to the array", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
