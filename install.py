"""Install Haze skills into one project. Existing customizations are never overwritten."""
import argparse
from pathlib import Path

SKILLS = ("haze-model", "haze-check", "haze-tests")
CLIENTS = {"copilot": ".github", "claude": ".claude", "codex": ".agents"}


def install(project, client):
    root = project.resolve(strict=True)
    if not root.is_dir():
        raise ValueError(f"not a project directory: {root}")
    files = []
    for name in SKILLS:
        target = root / CLIENTS[client] / "skills" / name / "SKILL.md"
        content = (Path(__file__).parent / "skills" / name / "SKILL.md").read_bytes()
        if target.resolve() != target or (target.exists() and target.read_bytes() != content):
            raise ValueError(f"not replacing a linked or customized skill: {target}")
        files.append((target, content))
    for target, content in files:
        if not target.exists():
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open("xb") as out:
                out.write(content)
        print(target)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", required=True, type=Path)
    parser.add_argument("--client", choices=CLIENTS, required=True)
    args = parser.parse_args()
    try:
        install(args.project, args.client)
    except (OSError, ValueError) as error:
        parser.exit(1, f"install failed: {error}\n")
