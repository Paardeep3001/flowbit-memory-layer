import json
import sys
from pathlib import Path

# allow importing the local `src` package when running the demo script
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.memory_store import MemoryStore
from src.create.recall import recall
from src.create.apply import apply_memories
from src.create.decide import decide
from src.create.learn import learn
from src.utils.confidence import combine
from src.utils.duplicate_check import is_duplicate


DATA = Path(__file__).parent / "sample_invoices.json"


def run():
    store = MemoryStore()
    data = json.loads(DATA.read_text())
    invoices = data.get("invoices", [])
    human_logs = data.get("human_corrections", {})

    seen = []

    outputs = {}

    # Run invoice #1 and simulate human correction
    inv1 = invoices[0]
    mems = recall(inv1, store)
    apply_res = apply_memories(inv1, mems)
    confs = [m.get("confidence", 0.0) for m in mems]
    decision = decide(apply_res.get("normalizedInvoice", {}), apply_res.get("proposedCorrections", []), combine(confs))

    out1 = {
        "normalizedInvoice": apply_res.get("normalizedInvoice"),
        "proposedCorrections": apply_res.get("proposedCorrections"),
        "requiresHumanReview": decision.get("requiresHumanReview"),
        "reasoning": decision.get("reasoning"),
        "confidenceScore": decision.get("confidenceScore"),
        "memoryUpdates": [],
        "auditTrail": apply_res.get("audit", [])
    }

    outputs[inv1["id"]] = out1
    seen.append(inv1)

    # Simulate human correction for inv1
    hc = human_logs.get(inv1["id"]) or {}
    learn_res = learn(inv1, hc, store)
    out1["memoryUpdates"] = learn_res.get("memoryUpdates")
    out1["auditTrail"].extend(learn_res.get("audit", []))

    # Run invoice #2 (same vendor) to show improved behavior
    inv2 = invoices[1]
    mems2 = recall(inv2, store)
    apply_res2 = apply_memories(inv2, mems2)
    confs2 = [m.get("confidence", 0.0) for m in mems2]
    decision2 = decide(apply_res2.get("normalizedInvoice", {}), apply_res2.get("proposedCorrections", []), combine(confs2))

    out2 = {
        "normalizedInvoice": apply_res2.get("normalizedInvoice"),
        "proposedCorrections": apply_res2.get("proposedCorrections"),
        "requiresHumanReview": decision2.get("requiresHumanReview"),
        "reasoning": decision2.get("reasoning"),
        "confidenceScore": decision2.get("confidenceScore"),
        "memoryUpdates": [],
        "auditTrail": apply_res2.get("audit", [])
    }

    outputs[inv2["id"]] = out2

    # Run invoice #3 (Parts AG) to show VAT correction suggestion
    inv3 = invoices[2]
    mems3 = recall(inv3, store)
    # for demo, if vendor has no VAT memory, add one after analyzing inv3
    apply_res3 = apply_memories(inv3, mems3)
    confs3 = [m.get("confidence", 0.0) for m in mems3]
    decision3 = decide(apply_res3.get("normalizedInvoice", {}), apply_res3.get("proposedCorrections", []), combine(confs3))

    out3 = {
        "normalizedInvoice": apply_res3.get("normalizedInvoice"),
        "proposedCorrections": apply_res3.get("proposedCorrections"),
        "requiresHumanReview": decision3.get("requiresHumanReview"),
        "reasoning": decision3.get("reasoning"),
        "confidenceScore": decision3.get("confidenceScore"),
        "memoryUpdates": [],
        "auditTrail": apply_res3.get("audit", [])
    }
    outputs[inv3["id"]] = out3

    # Save outputs
    outdir = Path(__file__).parent / "outputs"
    outdir.mkdir(exist_ok=True)
    for k, v in outputs.items():
        p = outdir / f"{k}.json"
        p.write_text(json.dumps(v, indent=2))

    print("Demo run complete. Outputs written to demo/outputs/*.json")


if __name__ == "__main__":
    run()
