"""Plan work from tree identity and complete changed-path evidence; API errors fail closed."""
import json
import os
import subprocess


def git(*args):
    return subprocess.check_output(['git', *args], text=True).strip()


def api(path):
    return json.loads(subprocess.check_output(['gh', 'api', path], text=True))


def pages(path):
    result = []
    for page in range(1, 1000):
        batch = api(f'{path}{"&" if "?" in path else "?"}per_page=100&page={page}')
        result.extend(batch)
        if len(batch) < 100:
            return result
    raise RuntimeError('Incomplete API pagination')


def site_path(path):
    return not (path.startswith(('docs/', 'frontier/')) or path.endswith('.md'))


def successful(repo, head, names):
    payload = api(f'repos/{repo}/commits/{head}/check-runs?filter=latest&per_page=100')
    runs = payload['check_runs']
    if len(runs) != payload['total_count']:
        return False
    latest = {}
    for run in runs:
        if run.get('app', {}).get('slug') == 'github-actions' and run['head_sha'] == head:
            if run['name'] not in latest or run['id'] > latest[run['name']]['id']:
                latest[run['name']] = run
    return all(name in latest and latest[name]['status'] == 'completed'
               and latest[name]['conclusion'] == 'success' for name in names)


def main():
    event = json.load(open(os.environ['GITHUB_EVENT_PATH']))
    repo = os.environ['GITHUB_REPOSITORY']
    tree = git('rev-parse', 'HEAD^{tree}')
    reused = False
    if os.environ['GITHUB_EVENT_NAME'] == 'pull_request':
        paths = [f[key] for f in pages(f'repos/{repo}/pulls/{event["number"]}/files') for key in ('filename', 'previous_filename') if key in f]
    else:
        # This is deliberately the first API request on master.
        prs = pages(f'repos/{repo}/commits/{os.environ["GITHUB_SHA"]}/pulls')
        for pr in prs:
            if not pr.get('merged_at') or pr['base']['ref'] != 'master':
                continue
            head = pr['head']['sha']
            commit = api(f'repos/{repo}/git/commits/{head}')
            if commit['tree']['sha'] == tree and successful(repo, head, ['verify', 'check', 'no-ai-attribution']):
                reused = True
                print(f'Reusing PR #{pr["number"]} exact head {head}, tree {tree}')
                break
        before = event.get('before', '')
        paths = git('diff', '--name-only', before, 'HEAD').splitlines() if before.strip('0') else ['build.py']
    changed_site = any(map(site_path, paths))
    site = changed_site and not reused
    browser = changed_site and any(p.endswith(('.py', '.js', '.cjs', '.css', '.toml', '.json', '.woff2', '.yml')) for p in paths if site_path(p))
    fonts = changed_site and any(p.startswith(('assets/fonts/', 'data/', '.agents/skills/kaojiten-verify-glyphs/', '.github/')) or p.endswith('.py') for p in paths if site_path(p))
    with open(os.environ['GITHUB_OUTPUT'], 'a') as out:
        for key, value in dict(tree=tree, reused=reused, site=site, browser=browser, fonts=fonts).items():
            print(f'{key}={str(value).lower()}', file=out)


if __name__ == '__main__':
    main()
