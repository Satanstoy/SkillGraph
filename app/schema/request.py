from pydantic import BaseModel
from typing import Optional

class AnalyzeRequest(BaseModel):
    """
    分析请求的数据结构。
    """
    api_key: Optional[str] = None
    base_url: Optional[str] = None
    job_context: str # 岗位名、JD 文本或 URL
