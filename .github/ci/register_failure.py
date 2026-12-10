"""Register a nonblocking master failure; bounded push retries preserve peer updates."""
import json
import os
from pathlib import Path
import subprocess

def git(*args):
    return subprocess.run(['git', *args], check=True, text=True, capture_output=True)

sha = os.environ['FAILED_SHA']
claim = f'ci-heavy-{sha[:12]}'
git('config', 'user.name', 'Louis Maddox')
git('config', 'user.email', 'louismmx@gmail.com')
path = Path(f'frontier/claims/{claim}.toml')
if not path.exists():
    fields = dict(id=claim, title='Repair advisory CI failure at '+sha[:12], kind='build',
                  zone='smooth', needs=['shell'], priority=1, status='open', programme=False,
                  owned_paths=[], mechanisms=['build-and-verification'], needs_louis='',
                  question='Diagnose the failing heavy suite at '+sha,
                  why=os.environ['RUN_URL'], stop_test='Reproduce once, classify and repair the failure.',
                  done_when='Exact-head heavy suite succeeds with a recorded diagnosis.',
                  premises=['.github/workflows/check.yml'], links=[os.environ['RUN_URL']])
    path.write_text(''.join(f'{k} = {json.dumps(v, ensure_ascii=False)}\n' for k,v in fields.items()))
    git('add', str(path))
    git('commit', '-m', 'Register advisory CI repair '+sha[:12])
    for attempt in range(3):
        pushed = subprocess.run(['git', 'push', 'origin', 'HEAD:master'])
        if pushed.returncode == 0:
            break
        git('pull', '--rebase', 'origin', 'master')
    else:
        raise SystemExit('Could not register repair claim after three concurrent updates')
