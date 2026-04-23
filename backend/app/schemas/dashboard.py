from pydantic import BaseModel

class PVDataPoint(BaseModel):
    hour_bucket: str
    pageviews: int
    unique_users: int
