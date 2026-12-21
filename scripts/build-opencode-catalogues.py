import argparse
import hashlib
import json
import os
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def write_catalogue(plugin, output):
    source = ROOT / plugin["source"]
    plugin_output = output / plugin["name"]
    entries = []
    skill_ids = set()

    for directory in plugin["skills"]:
        for entry in sorted((source / directory).rglob("SKILL.md")):
            skill_dir = entry.parent
            skill_id = skill_dir.name
            if skill_id in skill_ids:
                raise ValueError(f"Duplicate skill ID {skill_id} in {plugin['name']}")
            skill_ids.add(skill_id)

            files = {
                path.relative_to(skill_dir).as_posix(): path.read_bytes()
                for path in skill_dir.rglob("*")
                if path.is_file()
                and not any(part.startswith(".") for part in path.relative_to(skill_dir).parts)
            }
            instructions = files["SKILL.md"].decode()
            for shared in plugin.get("shared_files", []):
                if shared in files:
                    raise ValueError(f"{skill_id} already has {shared}")
                reference = source / shared
                original_link = Path(os.path.relpath(reference, skill_dir)).as_posix()
                instructions = instructions.replace(f"]({original_link})", f"]({shared})")
                files[shared] = reference.read_bytes()
            files["SKILL.md"] = instructions.encode()

            digests = {}
            for name, content in sorted(files.items()):
                destination = plugin_output / skill_id / name
                destination.parent.mkdir(parents=True, exist_ok=True)
                destination.write_bytes(content)
                digests[name] = hashlib.sha256(content).hexdigest()

            version = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
            entries.append({"name": skill_id, "version": version, "files": list(digests)})

    if not entries:
        raise ValueError(f"No skills in {plugin['name']}")
    index = json.dumps({"skills": entries}, indent=2)
    (plugin_output / "index.json").write_text(index + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description="Build OpenCode HTTP skill catalogues.")
    parser.add_argument("output", type=Path, help="New directory for the generated site")
    output = parser.parse_args().output
    output.mkdir(parents=True)

    manifest = json.loads((ROOT / ".opencode/marketplace.json").read_text(encoding="utf-8"))
    for plugin in manifest["plugins"]:
        write_catalogue(plugin, output / "skills")


if __name__ == "__main__":
    main()
