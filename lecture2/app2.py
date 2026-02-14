from pydantic import BaseModel, Field
from datetime import datetime
import uuid

class SensorReading(BaseModel):
    device_id: str = Field(min_length=12, max_length=12, exclude=True)
    transaction_id: str = Field(default_factory=uuid.uuid4, exclude=True)
    temperature: float
    humidity: float
    battery: int = Field(gt=0, lt=100, multiple_of=5)
    timestamp: datetime = Field(default_factory=datetime.now)


new_reading = SensorReading(device_id="234567234567", temperature="34.2", humidity=80, battery=60)

print(new_reading)
print(new_reading.model_dump_json())