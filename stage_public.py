"""Stage the verified, explicitly public GitHub profile in a clean repository.

Do not add the current DSH workspace to the repository or upload review artifacts.
Only the allowlisted files below are committed and pushed. The optional push uses
the user's already configured Git credential manager; no credentials are read or printed.
"""
from pathlib import Path
import argparse
import shutil
import subprocess
import tempfile

SOURCE = Path(__file__).resolve().parent
PUBLIC = (
    'README.md',
    'index.html',
    'assets/hero.svg',
    'assets/knock-on.svg',
    '.github/workflows/profile.yml',
    'profile.py',
    'scene.py',
    'build.py',
    'refresh.py',
    'write_readme.py',
    'DESIGN.md',
    'assets/profile.html',
    'assets/knock-live.js',
)
ORIGINAL = SOURCE.parent
REPO_URL = 'https://github.com/YM555/YM555.git'


def git(args, cwd):
    proc = subprocess.run(['git', *args], cwd=str(cwd), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding='utf-8', errors='replace')
    text = proc.stdout or ''
    # Never emit accidental secret-like tokens from a command's output.
    if any(token in text.lower() for token in ('ghp_', 'github_pat_', 'authorization:', 'bearer ')):
        raise RuntimeError('Abort due to credential-like text in Git output')
    print(text.rstrip())
    if proc.returncode:
        raise RuntimeError(f'git {" ".join(args[:2])} 返回 {proc.returncode}')
    return text


def git_auth(args, cwd, allow_prompt=False):
    # Permit only Git Credential Manager to use the selected user's GitHub identity. The
    # system proxy is explicitly local; no credentials are forwarded to that proxy.
    env_args = ['-c', 'credential.interactive=' + ('yes' if allow_prompt else 'never'), '-c', 'http.proxy=http://127.0.0.1:10808', '-c', 'https.proxy=http://127.0.0.1:10808']
    return git(env_args + args, cwd)


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--push', action='store_true')
    ap.add_argument('--retry-actions', action=argparse.BooleanOptionalAction)
    ap.add_argument('--dir', type=Path, default=ORIGINAL/'github-profile-publish')
    args=ap.parse_args()
    for rel in PUBLIC:
        assert (SOURCE/rel).is_file(), rel
    out = args.dir.resolve()
    assert out.parent in (ORIGINAL.resolve(), Path(tempfile.gettempdir()).resolve()), str(out)
    if not out.exists():
        out.mkdir(parents=True)
        for rel in PUBLIC:
            dest=out/rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(SOURCE/rel,dest)
    elif not (out/'.git').is_dir():
        raise RuntimeError('发布目录已存在，但不是由本脚本初始化的 Git 仓库')
    expected_remote='https://github.com/YM555/YM555.git'
    if not (out/'.git').exists():
        git(['init','-b','main'],out)
        git(['remote','add','origin',REPO_URL],out)
    else:
        remote=git(['remote','get-url','origin'],out).strip()
        assert remote==expected_remote, remote
        assert git(['symbolic-ref','--short','HEAD'],out).strip()=='main'
    git(['config','user.name','yhm'],out)
    git(['config','user.email','41898282+github-actions[bot]@users.noreply.github.com'],out)
    git(['config','credential.https://github.com.helper',''],out)
    git(['config','credential.https://github.com.helper','manager'],out)
    if args.retry_actions:
        # Open a new commit to re-run the workflow when onboarding initialization fails.
        note=out/'assets/publish-note.txt'
        note.write_text('Published on GitHub; re-run onboarding after checking permissions.\n',encoding='utf-8')
        git(['add',str(note.relative_to(out))],out)
        git(['commit','-m','fix(profile): rerun onboarding workflow'],out)
    else:
        git(['add',*PUBLIC],out)
        if not args.retry_actions and git(['status','--porcelain'],out).strip():
            git(['commit','-m','feat(profile): Knock on — YM555 interactive home page'],out)
    git(['log','-1','--stat'],out)
    if args.push:
        result=git_auth(['push','-u','origin','main'],out,allow_prompt=True)
        print('推送命令已完成。')
    else:
        print('已准备干净、仅含交付文件的发布仓库。')


if __name__=='__main__':
    main()
