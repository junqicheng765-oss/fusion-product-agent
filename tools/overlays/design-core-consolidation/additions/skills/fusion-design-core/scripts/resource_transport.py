"""Pinned resource transport; credentials are read only when fetching a file."""
import os
import re
import subprocess
from urllib.parse import quote
from urllib.error import HTTPError
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener

GITLAB_REPOSITORY = 'https://git.17usoft.com/matrix-expert/product'
API_PREFIX = 'https://git.17usoft.com/api/v4/projects/matrix-expert%2Fproduct/repository/files/'


class TransportError(Exception):
    pass


def repository_url(value):
    if value == GITLAB_REPOSITORY:
        return value
    match = re.fullmatch(r'https://github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+?)(?:\.git)?/?', value) if isinstance(value, str) else None
    if match and all(part not in ('.', '..') for part in match.groups()):
        return 'https://github.com/' + '/'.join(match.groups())
    raise TransportError('resource repository must be the company GitLab repository or an HTTPS GitHub repository URL')


def resource_url(repository, revision, relative):
    repository = repository_url(repository)
    if not re.fullmatch('[0-9a-f]{40}', revision):
        raise TransportError('resource revision must be a pinned 40-character commit hash')
    if repository == GITLAB_REPOSITORY:
        return API_PREFIX + quote(relative, safe='') + '/raw?ref=' + revision
    return ('https://raw.githubusercontent.com/' + repository.removeprefix('https://github.com/') +
            '/' + revision + '/' + quote(relative, safe='/'))


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, request, file_pointer, code, message, headers, new_url):
        raise TransportError('resource download redirect is forbidden; expected the pinned commit URL')


def _gitlab_token():
    explicit = os.environ.get('FUSION_GITLAB_TOKEN')
    if explicit:
        return _checked_token(explicit)
    environment = dict(os.environ, GIT_TERMINAL_PROMPT='0', GCM_INTERACTIVE='never')
    try:
        result = subprocess.run(
            ['git', '-c', 'credential.interactive=false', 'credential', 'fill'],
            input='protocol=https\nhost=git.17usoft.com\npath=matrix-expert/product.git\n\n',
            text=True, capture_output=True, timeout=10, env=environment, check=False)
        values = dict(line.split('=', 1) for line in result.stdout.splitlines() if '=' in line)
        if result.returncode == 0 and values.get('password'):
            return _checked_token(values['password'])
    except (OSError, subprocess.TimeoutExpired):
        pass
    raise TransportError('GitLab resource access requires an existing HTTPS Git credential or FUSION_GITLAB_TOKEN with read access; no login prompt was opened')


def _checked_token(value):
    if not re.fullmatch(r'[!-~]+', value):
        raise TransportError('GitLab credential is not a valid token; credential contents were omitted')
    return value


def open_resource(url, timeout):
    # Only this exact project API receives credentials. Redirects are rejected
    # before a second request, and proxy settings cannot forward credentials.
    if url.startswith(API_PREFIX):
        if not re.fullmatch(re.escape(API_PREFIX) + r'[^/?#]+/raw\?ref=[0-9a-f]{40}', url):
            raise TransportError('invalid pinned GitLab resource URL')
        request = Request(url, headers={'PRIVATE-TOKEN': _gitlab_token()})
    elif re.fullmatch(r'https://raw\.githubusercontent\.com/[^/?#]+/[^/?#]+/[0-9a-f]{40}/[^?#]+', url):
        request = Request(url)
    else:
        raise TransportError('untrusted resource URL')
    try:
        return build_opener(ProxyHandler({}), NoRedirect()).open(request, timeout=timeout)
    except HTTPError as exc:
        if url.startswith(API_PREFIX) and exc.code in (401, 403):
            raise TransportError('GitLab denied resource access; verify the token and repository read permission') from None
        raise
