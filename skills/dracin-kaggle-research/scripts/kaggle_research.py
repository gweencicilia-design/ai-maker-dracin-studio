#!/usr/bin/env python3
"""Kaggle Research Module — registry notebook eksperimen + hasil pengujian.

Modul penelitian/eksperimen saja: BUKAN server produksi, BUKAN pengganti
Flow/Veo. Tidak menyimpan/menampilkan API key. Status koneksi hanya
melaporkan ada/tidak CLI & kredensial lokal, tanpa membaca isinya.
"""
import argparse, json, os, pathlib, shutil, sys, datetime

HERE = pathlib.Path(__file__).resolve().parent
DEFAULT_REGISTRY = HERE / "research-registry.json"

def load_registry(path):
    p = pathlib.Path(path)
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    return {"notebooks": [], "experiments": []}

def save_registry(path, data):
    p = pathlib.Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n",
                 encoding="utf-8")

def cmd_status(args):
    cli = shutil.which("kaggle")
    cred_file = pathlib.Path.home() / ".kaggle" / "kaggle.json"
    env_cred = bool(os.environ.get("KAGGLE_USERNAME") and os.environ.get("KAGGLE_KEY"))
    connected = bool(cli and (cred_file.exists() or env_cred))
    print(json.dumps({
        "ok": True,
        "module": "kaggle-research",
        "role": "research_experimentation_only",
        "not_a_replacement_for": "Google Flow/Veo",
        "account_connection": "Connected" if connected else "Disconnected",
        "kaggle_cli_installed": bool(cli),
        "credentials_present": bool(cred_file.exists() or env_cred),
        "notebook_access": "unknown" if not connected else "cli_available_unverified",
        "gpu_availability": "unknown",
        "quota": "unknown",
        "note": ("GPU/quota unknown sampai akun Kaggle pemilik terhubung "
                 "dan run nyata terbukti. Kredensial dimasukkan pemilik "
                 "lewat secure credential prompt, bukan chat."),
    }, ensure_ascii=False, indent=2))
    return 0

def cmd_add_notebook(args):
    data = load_registry(args.registry)
    entry = {"title": args.title, "ref": args.ref, "purpose": args.purpose,
             "dataset": args.dataset, "dataset_license": args.license,
             "status": args.status,
             "added": datetime.date.today().isoformat()}
    data["notebooks"].append(entry)
    save_registry(args.registry, data)
    print(json.dumps({"ok": True, "notebook": entry,
                      "total_notebooks": len(data["notebooks"])},
                     ensure_ascii=False, indent=2))
    return 0

def cmd_list_notebooks(args):
    data = load_registry(args.registry)
    print(json.dumps({"ok": True, "notebooks": data["notebooks"]},
                     ensure_ascii=False, indent=2))
    return 0

def cmd_record_experiment(args):
    data = load_registry(args.registry)
    entry = {"model": args.model, "task": args.task, "dataset": args.dataset,
             "dataset_license": args.license, "metric": args.metric,
             "result": args.result, "conclusion": args.conclusion,
             "label": args.label,
             "recorded": datetime.date.today().isoformat()}
    data["experiments"].append(entry)
    save_registry(args.registry, data)
    print(json.dumps({"ok": True, "experiment": entry,
                      "total_experiments": len(data["experiments"])},
                     ensure_ascii=False, indent=2))
    return 0

def cmd_list_experiments(args):
    data = load_registry(args.registry)
    print(json.dumps({"ok": True, "experiments": data["experiments"]},
                     ensure_ascii=False, indent=2))
    return 0

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--registry", default=str(DEFAULT_REGISTRY))
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status")
    p = sub.add_parser("add-notebook")
    p.add_argument("--title", required=True); p.add_argument("--ref", required=True)
    p.add_argument("--purpose", default=""); p.add_argument("--dataset", default="")
    p.add_argument("--license", default="needs_verification")
    p.add_argument("--status", default="planned")
    sub.add_parser("list-notebooks")
    p = sub.add_parser("record-experiment")
    p.add_argument("--model", required=True); p.add_argument("--task", required=True)
    p.add_argument("--dataset", default="")
    p.add_argument("--license", default="needs_verification")
    p.add_argument("--metric", default=""); p.add_argument("--result", default="")
    p.add_argument("--conclusion", default="")
    p.add_argument("--label", default="nyata", choices=["nyata", "contoh"])
    sub.add_parser("list-experiments")
    args = ap.parse_args()
    return {"status": cmd_status, "add-notebook": cmd_add_notebook,
            "list-notebooks": cmd_list_notebooks,
            "record-experiment": cmd_record_experiment,
            "list-experiments": cmd_list_experiments}[args.cmd](args)

if __name__ == "__main__":
    raise SystemExit(main())
