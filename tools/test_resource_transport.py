"""Credential confinement and failure behavior for the private resource store."""
import os
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch
from urllib.error import HTTPError

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'package/skills/fusion-design-core/scripts'))
import resource_transport as transport


class TransportTests(unittest.TestCase):
    def setUp(self):
        self.url = transport.resource_url(transport.GITLAB_REPOSITORY, 'a' * 40,
                                          'visual-reference-library/images/example.webp')

    def test_private_token_is_only_attached_to_exact_project_api(self):
        with patch.object(transport, '_gitlab_token', return_value='test-placeholder') as credential, \
                patch.object(transport, 'build_opener') as factory:
            transport.open_resource(self.url, 20)
            request = factory.return_value.open.call_args.args[0]
            self.assertEqual(request.get_header('Private-token'), 'test-placeholder')
            self.assertEqual(request.full_url, self.url)
            self.assertEqual(factory.call_args.args[0].proxies, {})
            credential.assert_called_once()

    def test_untrusted_host_project_ref_or_userinfo_never_reads_credentials(self):
        for url in (self.url.replace('git.17usoft.com', 'other.invalid'),
                    self.url.replace('matrix-expert%2Fproduct', 'other%2Fproject'),
                    self.url.replace('ref=' + 'a' * 40, 'ref=main'),
                    self.url.replace('https://', 'https://user:password@'),
                    self.url + '&token=bad'):
            with self.subTest(url=url), patch.object(transport, '_gitlab_token') as credential:
                with self.assertRaises(transport.TransportError):
                    transport.open_resource(url, 20)
                credential.assert_not_called()

    def test_github_compatibility_request_has_no_company_credentials(self):
        url = transport.resource_url('https://github.com/example/resources', 'b' * 40, 'images/a.webp')
        with patch.object(transport, '_gitlab_token') as credential, patch.object(transport, 'build_opener') as factory:
            transport.open_resource(url, 20)
            self.assertFalse(factory.return_value.open.call_args.args[0].headers)
            credential.assert_not_called()

    def test_redirects_stop_before_a_second_request(self):
        for destination in ('https://other.invalid/file', self.url, '/users/sign_in'):
            with self.assertRaisesRegex(transport.TransportError, 'redirect is forbidden'):
                transport.NoRedirect().redirect_request(None, None, 302, '', {}, destination)

    def test_credential_helper_is_noninteractive_and_errors_omit_output(self):
        result = subprocess.CompletedProcess([], 1, 'password=test-private-value', 'private helper output')
        with patch.dict(os.environ, {'FUSION_GITLAB_TOKEN': ''}), \
                patch.object(transport.subprocess, 'run', return_value=result) as helper:
            with self.assertRaisesRegex(transport.TransportError, 'read access') as error:
                transport._gitlab_token()
            self.assertNotIn('test-private-value', str(error.exception))
            self.assertEqual(helper.call_args.kwargs['env']['GIT_TERMINAL_PROMPT'], '0')
            self.assertIn('path=matrix-expert/product.git', helper.call_args.kwargs['input'])

    def test_invalid_token_and_permission_failure_are_actionable_without_secrets(self):
        with patch.dict(os.environ, {'FUSION_GITLAB_TOKEN': 'private\nvalue'}):
            with self.assertRaisesRegex(transport.TransportError, 'contents were omitted'):
                transport._gitlab_token()
        with patch.object(transport, '_gitlab_token', return_value='test-placeholder'), \
                patch.object(transport, 'build_opener') as factory:
            factory.return_value.open.side_effect = HTTPError(self.url, 403, 'forbidden', {}, None)
            with self.assertRaisesRegex(transport.TransportError, 'read permission'):
                transport.open_resource(self.url, 20)
