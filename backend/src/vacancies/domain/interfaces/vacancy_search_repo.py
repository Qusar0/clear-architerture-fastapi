from typing import List
import abc

from src.core.domain.entities import BulkResult
from src.vacancies.domain.entities import Vacancy, VacancySearchQuery


class IVacancySearchRepository(abc.ABC):
    """Интерфейс для поиска вакансий."""

    @abc.abstractmethod
    async def bulk_add(self, vacancies: List[Vacancy]) -> BulkResult:
        """Добавляет список вакансий в индексный поиск.

        Args:
            vacancies (List[Vacancy]): Список вакансий

        Returns:
            BulkResult: Результат выполения операции индексации
        """
        pass

    @abc.abstractmethod
    async def search(self, query: VacancySearchQuery):
        """Проводит поиск по проиндексированным вакансиям

        Args:
            query (VacancySearchQuery): Фильтры запроса
        """
        pass