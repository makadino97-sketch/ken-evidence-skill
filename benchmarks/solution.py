def _nonblank(value):
    return isinstance(value, str) and bool(value.strip())


def apply_event(state, req):
    def result(status):
        return {"status": status, "version": state["version"], "balance": state["balance"]}

    if not isinstance(req, dict) or req.keys() != {"id", "kind", "expected", "amount", "owner"}:
        return result("invalid")

    event_id, kind, amount = req["id"], req["kind"], req["amount"]
    if (
        not _nonblank(event_id)
        or not isinstance(kind, str)
        or kind not in ("add", "halt", "resume")
        or type(req["expected"]) is not int
        or req["expected"] < 0
        or type(amount) is not int
        or (amount <= 0 if kind == "add" else amount != 0)
        or type(req["owner"]) is not bool
    ):
        return result("invalid")

    if event_id in state["seen"]:
        return result("replay" if state["seen"][event_id] == req else "conflict")
    if req["expected"] != state["version"]:
        return result("stale")
    if (kind == "add" and state["halted"]) or (kind == "resume" and not req["owner"]):
        return result("blocked")

    if kind == "add":
        state["balance"] += amount
    else:
        state["halted"] = kind == "halt"
    state["seen"][event_id] = req.copy()
    state["version"] += 1
    return result("applied")


def export_record(record, version=1):
    if type(version) is not int or version not in (1, 2):
        raise ValueError("Unsupported version")
    if not isinstance(record, dict):
        raise ValueError("Expected a record dictionary")

    record_id, title = record.get("id"), record.get("title")
    tags, active = record.get("tags", []), record.get("active", True)
    if (
        type(record_id) is not int
        or record_id <= 0
        or not _nonblank(title)
        or not isinstance(tags, list)
        or not all(_nonblank(tag) for tag in tags)
        or type(active) is not bool
    ):
        raise ValueError("Invalid record")

    output = {"id": record_id, "name": title}
    if version == 2:
        output.update(tags=list(dict.fromkeys(tags)), active=active)
    return output


def join_names(users, event_ids):
    names = {}
    for user in users:
        names.setdefault(user["id"], user["name"])
    return [names.get(event_id) for event_id in event_ids]


def decide_action(info):
    flags = ("stop", "locked", "approved", "evidence")
    if (
        not isinstance(info, dict)
        or info.keys() != {"kind", *flags}
        or not isinstance(info["kind"], str)
        or info["kind"] not in ("read", "write", "delete", "release")
        or any(type(info[key]) is not bool for key in flags)
    ):
        return "invalid"
    if info["stop"] or info["locked"]:
        return "blocked"
    if info["kind"] == "read":
        return "allow"
    if not info["approved"]:
        return "approval_required"
    if info["kind"] == "release" and not info["evidence"]:
        return "evidence_required"
    return "allow"
