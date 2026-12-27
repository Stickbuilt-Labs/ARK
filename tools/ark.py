"""Copy one ARK starter or check a vault's entry points locally."""

import argparse
import json
import re
import stat
from pathlib import Path
from urllib.parse import unquote


STARTERS = Path(__file__).resolve().parents[1] / "architectures"
SECTIONS = {
    "personal": ("areas", "goals", "people", "projects"),
    "personal-domains": ("health", "health/fitness", "finance", "travel", "goals", "projects", "people"),
    "team": ("decisions", "domains", "goals", "runbooks"),
}


def inspect_path(root, name, *, read=False):
    """Check components before descending. Never resolve an untrusted link."""
    if not name or name.startswith("/") or any(c in name for c in "\\:\x00"):
        return "unsafe", None
    parts = Path(name).parts
    depth = 0
    for part in parts:
        depth += -1 if part == ".." else 1
        if depth < 0:
            return "unsafe", None
    path = root
    try:
        for part in (".", *parts):
            path = path.parent if part == ".." else path / part
            info = path.lstat()
            if stat.S_ISLNK(info.st_mode) or getattr(info, "st_reparse_tag", 0):
                return "unsafe", None
        if not read and stat.S_ISDIR(info.st_mode):
            return "ok", path
        if not stat.S_ISREG(info.st_mode) or (read and info.st_nlink > 1):
            return "unsafe", None
        if not read:
            return "ok", path
        data = path.read_bytes()
        if not data.decode("utf-8-sig").strip():
            return "empty", None
        return "ok", data
    except (FileNotFoundError, NotADirectoryError):
        return "missing", None
    except (OSError, UnicodeError):
        return "unverified", None


def init(starter, dest):
    # Preflight an explicit allowlist. Never copy the whole working directory.
    names = ["README.md", "AGENTS.md"]
    names.extend(f"{part}/README.md" for part in SECTIONS[starter])
    files = {}
    for name in names:
        status, data = inspect_path(STARTERS, f"{starter}/{name}", read=True)
        if status != "ok":
            raise ValueError("Starter unavailable or unsafe. Use a clean ARK checkout.")
        files[name] = data
    if dest.parent.is_symlink():
        raise ValueError("Choose a destination with a regular parent directory.")
    dest.mkdir(mode=0o700)
    for name, data in files.items():
        out = dest / name
        if out.parent != dest:
            out.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        with out.open("xb") as f:
            f.write(data)


# Only ordinary inline links. Flag unfamiliar syntax instead of guessing a target.
LINK = re.compile(r'\]\(\s*(?:<([^>]+)>|([^\s()<>]+))(?:\s+"[^"]*")?\s*\)|\]\(|\[\[|\]\[|^\s*\[[^]]+\]:')


def link_status(root, parent, target):
    if not target or re.match(r"^(https?://|mailto:)", target, re.I):
        return "unverified"
    raw = re.split(r"[?#]", target, maxsplit=1)[0]
    if not raw or re.search(r"%(?![0-9a-fA-F]{2})", raw):
        return "unverified"
    try:
        name = unquote(raw, errors="strict")
    except UnicodeError:
        return "unverified"
    if name.startswith("/") or "\\" in name or ":" in name:
        return "unsafe"
    return inspect_path(root, (parent / name).as_posix())[0]


def check(root, index, guide):
    result = {"index": None, "guide": None, "checked": 0, "issues": []}
    result["guide"], _ = inspect_path(root, guide, read=True)
    result["index"], data = inspect_path(root, index, read=True)
    if data:
        parent = Path(index).parent
        fence = None
        for number, line in enumerate(data.decode("utf-8-sig").splitlines(), 1):
            marker = line.lstrip()[:3]
            if marker in ("```", "~~~"):
                fence = None if marker == fence else fence or marker
                continue
            if fence:
                continue
            for match in LINK.finditer(re.sub(r"`[^`]*`", "", line)):
                status = link_status(root, parent, match[1] or match[2])
                if status == "ok":
                    result["checked"] += 1
                else:
                    result["issues"].append({"line": number, "status": status})
    return result


def check_reference(manifest, expected):
    """Compare an approved identifier literally without following any reference."""
    status, data = inspect_path(manifest.parent, manifest.name, read=True)
    if status != "ok":
        return status
    try:
        domain = json.loads(data.decode("utf-8-sig"))
    except (ValueError, RecursionError):
        return "invalid"
    refs = domain.get("knowledge_base_refs") if isinstance(domain, dict) else None
    if not isinstance(refs, list) or not refs or not all(
            isinstance(ref, str) and ref.strip() for ref in refs):
        return "invalid"
    return "listed" if expected in refs else "not_listed"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    create = commands.add_parser("init", help="Copy the selected starter to a new directory")
    create.add_argument("starter", choices=SECTIONS)
    create.add_argument("dest", type=Path)
    verify = commands.add_parser("check", help="Check entry points and local inline link paths")
    verify.add_argument("vault", type=Path)
    verify.add_argument("--index", default="README.md", help="Vault-relative index path")
    verify.add_argument("--guide", default="AGENTS.md", help="Vault-relative guidance path")
    verify.add_argument("--cobra", nargs=2, metavar=("MANIFEST", "REFERENCE"),
                        help="Check for an exact reference in one local COBRA domain JSON file")
    verify.add_argument("--json", action="store_true")
    args = parser.parse_args()
    if args.command == "init":
        try:
            init(args.starter, args.dest)
        except ValueError as error:
            print(error)
            return 1
        except FileExistsError:
            print("Destination already exists. Choose a new directory.")
            return 1
        except OSError:
            print("Copy failed. Check the parent directory and permissions. A partial copy may remain.")
            return 1
        count = "six" if args.starter in ("personal", "team") else str(len(SECTIONS[args.starter]) + 2)
        print(f"Created {args.starter} vault with {count} starter files.")
        return 0

    report = check(args.vault, args.index, args.guide)
    if args.cobra:
        report["cobra_reference"] = check_reference(Path(args.cobra[0]), args.cobra[1])
    if args.json:
        print(json.dumps(report))
    else:
        print(f"Index {report['index']} | Guide {report['guide']} | Local paths checked {report['checked']}")
        for issue in report["issues"]:
            print(f"Index line {issue['line']} | {issue['status']}")
        if args.cobra:
            print(f"COBRA reference {report['cobra_reference']}")
    return int(report["index"] != "ok" or report["guide"] != "ok" or
               bool(report["issues"]) or report.get("cobra_reference", "listed") != "listed")


if __name__ == "__main__":
    raise SystemExit(main())
