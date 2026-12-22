import ast
import hashlib
from pathlib import Path
from types import ModuleType

SOURCES = {
    "f1_local.py": {"tables", "canonical"},
    "f2_local.py": {"snapshot"},
    "f8_release.py": {"preserved", "index_signature"},
    "f11_release.py": {
        "PROVIDER_KINDS",
        "INDEX_KINDS",
        "TRIGGER_GUARDS",
        "ReleaseFailure",
        "catalog_ddl",
        "ddl_pair",
        "snapshot_difference",
        "provider_index_signature",
        "canonical_kind_predicate",
        "trigger_name",
        "index_properties",
        "trigger_properties",
        "compare_restored",
        "security_catalog",
    },
}


def build_support(root):
    header = ast.parse(
        "import hashlib\nimport json\nimport re\nfrom types import SimpleNamespace\n"
        "from psycopg import sql\nfrom app.models.identity import Base\n"
    )
    hashes = {}
    for name, required in SOURCES.items():
        path = Path(root) / "backend/tools" / name
        content = path.read_bytes()
        hashes[name] = hashlib.sha256(content).hexdigest()
        found = set()
        for node in ast.parse(content).body:
            names = (
                {node.name}
                if isinstance(node, ast.FunctionDef | ast.ClassDef)
                else {target.id for target in node.targets if isinstance(target, ast.Name)}
                if isinstance(node, ast.Assign)
                else set()
            )
            if names & required:
                if not names <= required:
                    raise ValueError("Unsupported support declaration")
                found.update(names)
                header.body.append(node)
        if found != required:
            raise ValueError("Incomplete immutable support functions")
    header.body.extend(
        ast.parse(
            "local=SimpleNamespace(canonical=canonical,tables=tables)\n"
            "SUPPORT_SOURCE_SHA256=" + repr(hashes) + "\n"
        ).body
    )
    header.body.extend(ast.parse('''
historical_preserved = preserved
def preserved(before, after, *, ledger=False):
    task_column = next((column for column in after.get("columns", [])
                        if tuple(column[:2]) == ("tasks", "requires_evidence")), None)
    original_task_column = any(tuple(column[:2]) == ("tasks", "requires_evidence")
                               for column in before.get("columns", []))
    if task_column is not None and not original_task_column:
        if tuple(task_column[:5]) != ("tasks", "requires_evidence", "boolean", "NO", "false"):
            raise RuntimeError("Unexpected task evidence column")
        if any(json.loads(row).get("requires_evidence") is not False
               for row in after["rows"].get("tasks", [])):
            raise RuntimeError("Unexpected task evidence initialization")
    description = next((column for column in after.get("columns", [])
                        if tuple(column[:2]) == ("subtasks", "description")), None)
    if description is not None and not any(tuple(column[:2]) == ("subtasks", "description")
                                           for column in before.get("columns", [])):
        if tuple(description[2:5]) != ("text", "NO", "''::text"):
            raise RuntimeError("Unexpected subtask description column")
        if any(json.loads(row).get("description") != "" for row in after["rows"]["subtasks"]):
            raise RuntimeError("Unexpected subtask description initialization")
    original = before["rows"].get("system_settings", [])
    current = after["rows"].get("system_settings", [])
    if not any(json.loads(row)["key"] == "evidence_allowed_types" for row in original):
        additions = [row for row in current if json.loads(row)["key"] == "evidence_allowed_types"]
        if additions:
            record = json.loads(additions[0])
            if (len(additions) != 1 or record["value"] != ["pdf", "png", "jpeg"]
                    or record["version"] != 1 or record.get("updated_by") is not None):
                raise RuntimeError("Unexpected evidence policy initialization")
            rows = dict(after["rows"])
            rows["system_settings"] = [row for row in current if row not in additions]
            after = dict(after, rows=rows)
    return historical_preserved(before, after, ledger=ledger)
''').body)
    return (ast.unparse(ast.fix_missing_locations(header)) + "\n").encode("utf-8")


def load_support():
    module = ModuleType("ocote_delivery_support")
    exec(
        compile(
            build_support(Path(__file__).resolve().parents[2]),
            "<immutable-delivery-support>",
            "exec",
        ),
        module.__dict__,
    )
    return module
