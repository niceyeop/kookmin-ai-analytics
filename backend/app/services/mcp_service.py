import json
from typing import Any
from dataclasses import dataclass, field

from app.services.bigquery_service import BigQueryGA4Service
from app.services.analytics_service import AnalyticsService


@dataclass
class MCPToolDefinition:
    name: str
    description: str
    input_schema: dict
    handler: Any = None


class MCPServer:
    def __init__(self):
        self.bq_service = BigQueryGA4Service()
        self.analytics_service = AnalyticsService()
        self.tools = {}
        self._register_tools()

    def _register_tools(self):
        tools = [
            MCPToolDefinition("query_realtime_pv", "실시간 PV 조회",
                {"type": "object", "properties": {"hours": {"type": "integer", "default": 24}}},
                self.bq_service.get_realtime_pv),
            MCPToolDefinition("query_section_analytics", "섹션별 분석",
                {"type": "object", "properties": {"days": {"type": "integer", "default": 7}}},
                self.bq_service.get_section_analytics),
            MCPToolDefinition("query_reporter_performance", "기자별 성과",
                {"type": "object", "properties": {"reporter_name": {"type": "string"}, "days": {"type": "integer", "default": 7}}},
                self.bq_service.get_reporter_performance),
            MCPToolDefinition("query_trending_keywords", "트렌딩 키워드",
                {"type": "object", "properties": {"days": {"type": "integer", "default": 3}}},
                self.bq_service.get_trending_keywords),
            MCPToolDefinition("recommend_articles", "메인 기사 추천",
                {"type": "object", "properties": {"count": {"type": "integer", "default": 10}}},
                self.analytics_service.recommend_main_articles),
        ]
        for tool in tools:
            self.tools[tool.name] = tool

    async def handle_request(self, method: str, params: dict) -> dict:
        handlers = {
            "initialize": self._handle_initialize,
            "tools/list": self._handle_list_tools,
            "tools/call": self._handle_call_tool,
        }
        handler = handlers.get(method)
        if not handler:
            return {"error": {"code": -32601, "message": f"Method not found: {method}"}}
        return await handler(params)

    async def _handle_initialize(self, params: dict) -> dict:
        return {"protocolVersion": "2024-11-05",
                "serverInfo": {"name": "kookmin-analytics-mcp", "version": "1.0.0"}}

    async def _handle_list_tools(self, params: dict) -> dict:
        return {"tools": [{"name": t.name, "description": t.description,
                           "inputSchema": t.input_schema} for t in self.tools.values()]}

    async def _handle_call_tool(self, params: dict) -> dict:
        tool = self.tools.get(params.get("name"))
        if not tool:
            return {"content": [{"type": "text", "text": "도구를 찾을 수 없습니다"}], "isError": True}
        try:
            result = await tool.handler(**params.get("arguments", {}))
            return {"content": [{"type": "text", "text": json.dumps(result, ensure_ascii=False, default=str)}], "isError": False}
        except Exception as e:
            return {"content": [{"type": "text", "text": f"오류: {str(e)}"}], "isError": True}
