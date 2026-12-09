"""Adapter selection at the Pocket Goblin provider boundary, after SelfModels validation."""
from adapters import MANIFEST, NAMES


def provider_request(payload, expert_id, runtime, dose=1.0):
    """Use an inventory freshly resolved on the target server, as in pilot.run."""
    if expert_id not in (*NAMES, "none") or type(dose) not in (float, int) or dose not in (0, .25, .5, .75, 1):
        raise ValueError("Unknown expert or unsupported scale")
    ids = runtime["ids"]
    if len(set(ids.values())) != len(ids) or any(type(i) is not int or i < 0 for i in ids.values()):
        raise ValueError("Ambiguous runtime IDs")
    for name, spec in zip(NAMES, MANIFEST["adapters"]):
        if name not in ids or runtime["adapter_sha256"].get(name) != spec["gguf_sha256"]:
            raise ValueError("Unverified runtime inventory")
    vector = [{"id": idx, "scale": dose if name == expert_id else 0.0} for name,idx in ids.items()]
    return {**payload, "lora": vector}
