import errno
import socket
import unittest
import urllib.error
from unittest.mock import patch

from scripts import check_links


class LinkCheckTests(unittest.TestCase):
    def test_network_route_failures_are_blocked(self):
        for error_number in (errno.ENETUNREACH, errno.EHOSTUNREACH):
            with self.subTest(error_number=error_number):
                error = urllib.error.URLError(OSError(error_number, "Unreachable route"))
                with patch.object(check_links.urllib.request, "urlopen", side_effect=error) as urlopen:
                    state, _ = check_links.check("https://example.org")
                self.assertEqual(state, "blocked")
                self.assertEqual(urlopen.call_count, 2)

    def test_connection_refused_is_dead(self):
        error = urllib.error.URLError(ConnectionRefusedError(errno.ECONNREFUSED, "Connection refused"))
        with patch.object(check_links.urllib.request, "urlopen", side_effect=error):
            state, _ = check_links.check("https://example.org")
        self.assertEqual(state, "dead")

    def test_temporary_dns_failure_is_blocked(self):
        error = urllib.error.URLError(socket.gaierror(socket.EAI_AGAIN, "Temporary DNS failure"))
        with patch.object(check_links.urllib.request, "urlopen", side_effect=error):
            state, _ = check_links.check("https://example.org")
        self.assertEqual(state, "blocked")

    def test_missing_dns_record_is_dead(self):
        error = urllib.error.URLError(socket.gaierror(socket.EAI_NONAME, "Unknown hostname"))
        with patch.object(check_links.urllib.request, "urlopen", side_effect=error):
            state, _ = check_links.check("https://example.org")
        self.assertEqual(state, "dead")
