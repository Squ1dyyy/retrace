"""Auto-generated async curl_cffi client by Retrace.

Session ID: 20261230-habr-live-0e34e2
Base URL: https://habr.com
"""

from __future__ import annotations

from typing import Any, Self

from curl_cffi.requests import AsyncSession, Headers

from .models import (
    GetKekV2ArticlesByArticleIdResponse,
    GetKekV2ArticlesMostReadingResponse,
    GetKekV2HubsResponse,
)


class HabrClient:
    """Async HTTP client generated from captured traffic."""

    def __init__(
        self,
        *,
        base_url: str = "https://habr.com",
        impersonate: str = "chrome124",
        timeout: float = 30.0,
        proxy: str | None = None,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.impersonate = impersonate
        self.timeout = timeout
        self.proxy = proxy
        self._session: AsyncSession | None = None

    async def __aenter__(self) -> Self:
        proxies = {"http": self.proxy, "https": self.proxy} if self.proxy else None
        self._session = AsyncSession(
            impersonate=self.impersonate,
            timeout=self.timeout,
            proxies=proxies,
        )
        return self

    async def __aexit__(self, *args: Any) -> None:
        await self.close()

    async def close(self) -> None:
        if self._session is not None:
            await self._session.close()
            self._session = None

    def _get_session(self) -> AsyncSession:
        if self._session is None:
            proxies = {"http": self.proxy, "https": self.proxy} if self.proxy else None
            self._session = AsyncSession(
                impersonate=self.impersonate,
                timeout=self.timeout,
                proxies=proxies,
            )
        return self._session

    def _build_headers(
        self,
        template: list[tuple[str, str | None, str | None, str | None]],
        extra: dict[str, str] | None = None,
    ) -> Headers:
        pairs: list[tuple[str, str]] = []
        for name, literal_val, secret_attr, secret_prefix in template:
            if secret_attr is not None:
                secret_val = getattr(self, secret_attr, None)
                if not secret_val:
                    continue
                if secret_prefix and not secret_val.startswith(secret_prefix):
                    value = f"{secret_prefix}{secret_val}"
                else:
                    value = secret_val
                pairs.append((name, value))
            elif literal_val is not None:
                pairs.append((name, literal_val))

        if extra:
            override_lower = {k.lower() for k in extra}
            pairs = [(k, v) for k, v in pairs if k.lower() not in override_lower]
            for k, v in extra.items():
                pairs.append((k, v))

        return Headers(pairs)

    async def get_kek_v2_articles_most_reading(
        self,
        fl: str,
        hl: str,
        headers: dict[str, str] | None = None,
    ) -> GetKekV2ArticlesMostReadingResponse:
        """GET /kek/v2/articles/most-reading"""
        session = self._get_session()
        path = "/kek/v2/articles/most-reading"
        url = f"{self.base_url}{path}"
        header_template: list[tuple[str, str | None, str | None, str | None]] = [
            ("Accept", "application/json, text/plain, */*", None, None),
            (
                "User-Agent",
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
                None,
                None,
            ),
            ("Referer", "https://habr.com/ru/articles/", None, None),
        ]
        req_headers = self._build_headers(header_template, extra=headers)
        params: list[tuple[str, str]] = []
        params.append(("fl", str(fl)))
        params.append(("hl", str(hl)))
        response = await session.request(
            "GET",
            url,
            params=params or None,
            headers=req_headers,
        )
        response.raise_for_status()
        return GetKekV2ArticlesMostReadingResponse.model_validate(response.json())

    async def get_kek_v2_articles_by_article_id(
        self,
        article_id: int,
        fl: str,
        hl: str,
        headers: dict[str, str] | None = None,
    ) -> GetKekV2ArticlesByArticleIdResponse:
        """GET /kek/v2/articles/{article_id}"""
        session = self._get_session()
        path = f"/kek/v2/articles/{article_id}"
        url = f"{self.base_url}{path}"
        header_template: list[tuple[str, str | None, str | None, str | None]] = [
            ("Accept", "application/json, text/plain, */*", None, None),
            (
                "User-Agent",
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
                None,
                None,
            ),
            ("Referer", "https://habr.com/ru/articles/", None, None),
        ]
        req_headers = self._build_headers(header_template, extra=headers)
        params: list[tuple[str, str]] = []
        params.append(("fl", str(fl)))
        params.append(("hl", str(hl)))
        response = await session.request(
            "GET",
            url,
            params=params or None,
            headers=req_headers,
        )
        response.raise_for_status()
        return GetKekV2ArticlesByArticleIdResponse.model_validate(response.json())

    async def get_kek_v2_hubs(
        self,
        fl: str,
        hl: str,
        page: int,
        headers: dict[str, str] | None = None,
    ) -> GetKekV2HubsResponse:
        """GET /kek/v2/hubs"""
        session = self._get_session()
        path = "/kek/v2/hubs"
        url = f"{self.base_url}{path}"
        header_template: list[tuple[str, str | None, str | None, str | None]] = [
            ("Accept", "application/json, text/plain, */*", None, None),
            (
                "User-Agent",
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
                None,
                None,
            ),
            ("Referer", "https://habr.com/ru/articles/", None, None),
        ]
        req_headers = self._build_headers(header_template, extra=headers)
        params: list[tuple[str, str]] = []
        params.append(("fl", str(fl)))
        params.append(("hl", str(hl)))
        params.append(("page", str(page)))
        response = await session.request(
            "GET",
            url,
            params=params or None,
            headers=req_headers,
        )
        response.raise_for_status()
        return GetKekV2HubsResponse.model_validate(response.json())
