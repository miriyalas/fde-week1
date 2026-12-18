"""Day 4 - Type hints, Pydantic, and async/await (the FastAPI/LLM-calling pattern).

Fetches 3 URLs concurrently with asyncio + httpx, parses each response with a
Pydantic model, and prints how long the whole batch took vs. a sequential
equivalent would have.

Install deps first:
    pip install httpx pydantic

Run:
    python async_fetch.py
"""

from __future__ import annotations

import asyncio
import time

import httpx
from pydantic import BaseModel, Field


class HttpStatusCheck(BaseModel):
    """What we care about from each response - validated and typed."""

    url: str
    status_code: int = Field(ge=100, le=599)
    elapsed_ms: float
    content_length: int


URLS: list[str] = [
    "https://httpbin.org/delay/1",
    "https://httpbin.org/delay/2",
    "https://httpbin.org/get",
]


async def fetch_one(client: httpx.AsyncClient, url: str) -> HttpStatusCheck:
    start = time.perf_counter()
    response = await client.get(url, timeout=10.0)
    elapsed_ms = (time.perf_counter() - start) * 1000
    return HttpStatusCheck(
        url=url,
        status_code=response.status_code,
        elapsed_ms=round(elapsed_ms, 1),
        content_length=len(response.content),
    )


async def fetch_all(urls: list[str]) -> list[HttpStatusCheck]:
    async with httpx.AsyncClient() as client:
        # asyncio.gather runs every fetch_one() call concurrently, not one
        # after another - this is the whole point of async here.
        tasks = [fetch_one(client, url) for url in urls]
        return await asyncio.gather(*tasks)


async def main() -> None:
    start = time.perf_counter()
    results = await fetch_all(URLS)
    total_s = time.perf_counter() - start

    for result in results:
        print(result.model_dump())

    slowest = max(r.elapsed_ms for r in results)
    print(f"\nTotal wall time: {total_s:.2f}s (slowest single call: {slowest / 1000:.2f}s)")
    print("If these ran one-by-one instead of concurrently, total time would be")
    print("roughly the SUM of each call's time, not just the slowest one.")


if __name__ == "__main__":
    asyncio.run(main())
