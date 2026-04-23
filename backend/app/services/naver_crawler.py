import aiohttp
from bs4 import BeautifulSoup
from datetime import datetime, timedelta
from typing import Optional
import re

from app.config import get_settings

settings = get_settings()


class NaverCPCrawler:
    def __init__(self):
        self.base_url = settings.NAVER_CP_BASE_URL
        self.session = None
        self.headers = {"User-Agent": "Mozilla/5.0 (compatible; KookminBot/1.0)"}

    async def _get_session(self) -> aiohttp.ClientSession:
        if self.session is None or self.session.closed:
            self.session = aiohttp.ClientSession(headers=self.headers)
        return self.session

    async def get_naver_article_stats(self, date_from: Optional[str] = None, date_to: Optional[str] = None) -> dict:
        if not date_from:
            date_from = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d")
        if not date_to:
            date_to = datetime.now().strftime("%Y-%m-%d")
        session = await self._get_session()
        try:
            async with session.get(f"{self.base_url}/stats/articles", params={"from": date_from, "to": date_to}) as resp:
                if resp.status != 200:
                    return {"success": False, "error": f"HTTP {resp.status}"}
                html = await resp.text()
                return self._parse_article_stats(html)
        except Exception as e:
            return {"success": False, "error": str(e)}

    def _parse_article_stats(self, html: str) -> dict:
        soup = BeautifulSoup(html, "html.parser")
        articles = []
        table = soup.find("table", class_="stat_table")
        if table:
            rows = table.find_all("tr")[1:]
            for row in rows:
                cols = row.find_all("td")
                if len(cols) >= 5:
                    articles.append({
                        "title": cols[0].get_text(strip=True),
                        "naver_pv": self._parse_number(cols[1].get_text(strip=True)),
                        "naver_uv": self._parse_number(cols[2].get_text(strip=True)),
                        "avg_read_time": cols[3].get_text(strip=True),
                        "published_date": cols[4].get_text(strip=True),
                    })
        return {"success": True, "data": articles, "total_rows": len(articles)}

    @staticmethod
    def _parse_number(text: str) -> int:
        cleaned = re.sub(r"[^\d]", "", text)
        return int(cleaned) if cleaned else 0

    async def close(self):
        if self.session and not self.session.closed:
            await self.session.close()
