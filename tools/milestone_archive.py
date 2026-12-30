"""Package an exact committed milestone, including historical commits."""
import argparse
import re
import subprocess
import zipfile
from pathlib import Path, PurePosixPath


def git(*args):
    return subprocess.check_output(['git', *args])


def excluded(name):
    p = PurePosixPath(name)
    return p.parts[0] in {'docs', '_build', 'narration', 'tts_scripts'} or p.suffix.lower() in {'.wav', '.mp3', '.m4a', '.ogg', '.flac'}


def archive(commit, version, output):
    if not re.fullmatch(r'1\.(?:[1-9]|1[0-4])\.00', version):
        raise ValueError('Not a chapter milestone')
    sha = git('rev-parse', '--verify', commit + '^{commit}').decode().strip()
    if git('show', f'{sha}:VERSION').decode().strip() != version:
        raise ValueError('Committed VERSION does not match milestone')
    paths = [p.decode('utf-8') for p in git('ls-tree', '-r', '--name-only', '-z', sha).split(b'\0') if p]
    expected = {p for p in paths if not excluded(p)}
    # Archive the commit without pathspec magic, then filter the ZIP itself.
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        raw = Path(tmp) / 'raw.zip'
        subprocess.run(['git', 'archive', '--format=zip', f'--output={raw}', sha], check=True)
        with zipfile.ZipFile(raw) as src, zipfile.ZipFile(output, 'w', compression=zipfile.ZIP_DEFLATED) as dst:
            dst.comment = src.comment
            for info in src.infolist():
                if not info.is_dir() and not excluded(info.filename):
                    dst.writestr(info, src.read(info))
        with zipfile.ZipFile(output) as z:
            if set(z.namelist()) != expected or z.testzip() is not None or z.read('VERSION').decode().strip() != version:
                raise ValueError('Archive inventory or integrity mismatch')
    print(f'Verified {len(expected)} files from {sha}')


def delta(commit, version, output, baseline):
    """Package changed tracked files and explicitly record removed paths."""
    sha = git('rev-parse', '--verify', commit + '^{commit}').decode().strip()
    base = git('rev-parse', '--verify', baseline + '^{commit}').decode().strip()
    subprocess.run(['git', 'merge-base', '--is-ancestor', base, sha], check=True)
    previous = f"1.{int(version.split('.')[1])-1}.00"
    if git('show', f'{base}:VERSION').decode().strip() != previous:
        raise ValueError('Previous milestone VERSION mismatch')
    if git('show', f'{sha}:VERSION').decode().strip() != version:
        raise ValueError('Committed VERSION mismatch')
    def inventory(ref):
        return {p.decode(): None for p in git('ls-tree', '-r', '--name-only', '-z', ref).split(b'\0') if p and not excluded(p.decode())}
    before, after = inventory(base), inventory(sha)
    changed = {p.decode() for p in git('diff', '--no-renames', '--name-only', '-z', base, sha).split(b'\0') if p} & after.keys()
    removed = sorted(before.keys() - after.keys())
    manifest = 'MILESTONE-DELETIONS.txt'
    if manifest in after or manifest in before:
        raise ValueError('Reserved deletion manifest path')
    with zipfile.ZipFile(output, 'w', compression=zipfile.ZIP_DEFLATED) as z:
        for path in sorted(changed):
            z.writestr(path, git('show', f'{sha}:{path}'))
        if removed:
            z.writestr(manifest, '\n'.join(removed) + '\n')
    with zipfile.ZipFile(output) as z:
        if z.testzip() or set(z.namelist()) != changed | ({manifest} if removed else set()):
            raise ValueError('Delta inventory or integrity mismatch')
    print(f'Verified delta from {base} to {sha}: {len(changed)} changed, {len(removed)} removed')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('commit')
    p.add_argument('version')
    p.add_argument('output')
    p.add_argument('--baseline')
    a = p.parse_args()
    if a.baseline:
        delta(a.commit, a.version, a.output, a.baseline)
    else:
        archive(a.commit, a.version, a.output)
