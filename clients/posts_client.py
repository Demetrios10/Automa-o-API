"""Cliente de endpoints REST para posts."""

from typing import Any

from playwright.sync_api import APIRequestContext, APIResponse

POSTS_ENDPOINT = "/posts"


def post_endpoint(post_id: int) -> str:
    return f"{POSTS_ENDPOINT}/{post_id}"


class PostsClient:
    def __init__(self, request: APIRequestContext) -> None:
        self.request = request

    def list_posts(self, user_id: int | None = None) -> APIResponse:
        params = {"userId": user_id} if user_id is not None else None
        return self.request.get(POSTS_ENDPOINT, params=params)

    def get_post(self, post_id: int) -> APIResponse:
        return self.request.get(post_endpoint(post_id))

    def create_post(self, payload: dict[str, Any]) -> APIResponse:
        return self.request.post(POSTS_ENDPOINT, data=payload)

    def replace_post(self, post_id: int, payload: dict[str, Any]) -> APIResponse:
        return self.request.put(post_endpoint(post_id), data=payload)

    def update_post(self, post_id: int, payload: dict[str, Any]) -> APIResponse:
        return self.request.patch(post_endpoint(post_id), data=payload)

    def delete_post(self, post_id: int) -> APIResponse:
        return self.request.delete(post_endpoint(post_id))
