from pydantic import BaseModel 
from typing import Any, Optional

class WeatherResponse(BaseModel):
    success: bool
    data: Optional[Any] = None
    message: Optional[str] = None