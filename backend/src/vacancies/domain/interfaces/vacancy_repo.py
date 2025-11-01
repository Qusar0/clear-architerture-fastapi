from typing import List
import abc

from src.core.domain.entities import BulkResult
from src.vacancies.domain.entities import Vacancy


class IVacancyRepository(abc.ABC):
    """Интерфейс для работы с вакансиями."""

    @abc.abstractmethod
    async def bulk_add_or_update(self, vacancies: List[Vacancy]) -> BulkResult:
        """Создаёт или обновляет информацию о вакансии

        Args:
            vacancies (List[Vacancy]): список вакансий

        Returns:
            BulkResult: результат выполнения операций
        """
        pass
