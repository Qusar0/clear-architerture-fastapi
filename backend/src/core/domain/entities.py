import datetime
from typing import Any, Union, Optional, List, Dict
from zoneinfo import ZoneInfo

from pydantic import BaseModel, model_validator, Field


class CustomModel(BaseModel):
    @model_validator(mode='after')
    def normalize_datetimes(self) -> 'CustomModel':
        """Нормализует все временные данные."""
        tz_moscow = ZoneInfo('Europe/Moscow')

        for _, value in self.__dict__.items():
            if isinstance(value, datetime.datetime):
                if value.tzinfo:
                    value = value.astimezone(tz_moscow)
                else:
                    value = value.replace(tzinfo=tz_moscow)
                value = value.replace(microsecond=0)

        return self


class BulkResult(BaseModel):
    success: int = Field(..., description='Количество успешно обработанных записей')
    failed: Union[int, List[Any]] = Field(
        default=0,
        description='Количество неудачных записей или список с деталями',
    )
    skipped: Optional[int] = Field(
        default=None,
        description='Количество пропущенных записей',
    )
    total: Optional[int] = Field(
        default=None,
        description='Общее количество обработанных записей',
    )
    meta: Optional[Dict[str, Any]] = Field(
        default=None,
        description='Дополнительная информация по выполненной операции',
    )