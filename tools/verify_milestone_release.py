"""Fail closed unless the published release has the expected metadata and assets."""
import json
import sys


def verify(data, tag):
    if data.get('tag_name') != tag or data.get('draft') is not False or data.get('prerelease') is not False or not data.get('published_at'):
        raise ValueError('Expected a published, non-draft chapter milestone')
    if not (data.get('body') or '').strip():
        raise ValueError('Missing release notes')
    assets = {a['name']: a for a in data.get('assets', [])}
    for suffix in ('source', 'changed-files'):
        name = f'IntroPhysics-{tag}-{suffix}.zip'
        a = assets.get(name, {})
        if a.get('state') != 'uploaded' or a.get('size', 0) <= 0:
            raise ValueError(f'Missing or incomplete release asset: {name}')


if __name__ == '__main__':
    verify(json.load(sys.stdin), sys.argv[1])
    print('Published milestone metadata and both archive assets verified')
