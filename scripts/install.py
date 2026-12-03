"""Copy the skill to a new directory only; preview unless --apply."""
import argparse
from pathlib import Path
import shutil
import sys

SOURCE = Path(__file__).resolve().parents[1] / 'skills' / 'careerlens'


def install(target, apply=False):
    target = Path(target).expanduser().absolute()
    if target.exists() or target.is_symlink():
        raise FileExistsError(f'Target already exists; nothing changed: {target}')
    if SOURCE == target or SOURCE in target.parents:
        raise ValueError('Target must be outside the skill source')
    print(f'{SOURCE} -> {target}')
    if not apply:
        print('Preview only. Use --apply after reviewing the destination.')
        return
    if not (SOURCE / 'SKILL.md').is_file():
        raise FileNotFoundError('Skill source is missing')
    # Exclusive mkdir also rejects a destination created after the initial check.
    target.mkdir(parents=True, exist_ok=False)
    try:
        for child in SOURCE.iterdir():
            dest = target / child.name
            if child.is_dir():
                shutil.copytree(child, dest, ignore=shutil.ignore_patterns('__pycache__'))
            else:
                shutil.copy2(child, dest)
    except Exception:
        # Only this invocation's newly created directory is eligible for cleanup.
        shutil.rmtree(target)
        raise
    print('Installed. Host discovery still needs to be verified.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--platform', choices=['codex', 'claude'])
    parser.add_argument('--target', help='Exact new skill directory; useful for isolated tests')
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    if bool(args.platform) == bool(args.target):
        parser.error('Choose exactly one of --platform or --target')
    destination = args.target or Path.home() / ('.agents/skills/careerlens' if args.platform == 'codex' else '.claude/skills/careerlens')
    try:
        install(destination, args.apply)
    except (OSError, ValueError) as exc:
        print(str(exc), file=sys.stderr); sys.exit(1)
