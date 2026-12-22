from pydantic import BaseModel, Field
from typing_extensions import Annotated


class MetricInput(BaseModel):
    """
    Pydantic model for infrastructure monitoring input.
    This model validates incoming server monitoring metrics
    before they are processed and stored in MongoDB.
    """
    server_name: Annotated[
        str, Field(min_length=1, max_length=100)
    ]
    cpu_usage: float = Field(ge=0, le=100)
    memory_usage: float = Field(ge=0, le=100)
    disk_usage: float = Field(ge=0, le=100)
    network_in: float = Field(ge=0)
    network_out: float = Field(ge=0)