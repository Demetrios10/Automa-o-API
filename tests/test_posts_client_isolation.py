"""Verifica isolamento de clientes e preservação de payloads."""

import unittest
from unittest.mock import create_autospec

from playwright.sync_api import APIRequestContext

from clients.posts_client import PostsClient


class TestPostsClientIsolation(unittest.TestCase):
    def test_requests_use_the_injected_context_only(self):
        first = create_autospec(APIRequestContext, instance=True)
        second = create_autospec(APIRequestContext, instance=True)

        PostsClient(first).get_post(7)
        PostsClient(second).list_posts(2)

        first.get.assert_called_once_with("/posts/7")
        second.get.assert_called_once_with("/posts", params={"userId": 2})

    def test_partial_update_does_not_change_payload(self):
        request = create_autospec(APIRequestContext, instance=True)
        payload = {"title": "QA"}

        PostsClient(request).update_post(7, payload)

        request.patch.assert_called_once_with("/posts/7", data={"title": "QA"})
        self.assertEqual(payload, {"title": "QA"})
