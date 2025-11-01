import abc
from typing import List, TypeVar, Generic

from src.vacancies.domain.entities import Vacancy


TSearchParams = TypeVar('TSearchParams')
TVacancy = TypeVar('TVacancy')
TVacancyResponse = TypeVar('TVacancyResponse')


class IVacancySourceClient(abc.ABC, Generic[TSearchParams, TVacancy, TVacancyResponse]):
    """
    Интерфейс для взаимодействия с внешними API вакансий.

    Этот контракт определяет общий интерфейс для клиентов, которые получают вакансии из сторонних API.

    Он предоставляет методы как для частичного, так и для полного поиска вакансий, в зависимости от возможностей API.

    Некоторые API поддерживают только постраничные или ограниченные ответы; этот метод
    абстрагируется от таких деталей и обеспечивает полный сбор данных.
    """

    @abc.abstractmethod
    async def get_vacancies(self, search_params: TSearchParams) -> List[Vacancy]:
        """Получает вакансии по заданным критериям."""
        pass

    @abc.abstractmethod
    async def get_all_vacancies(self, search_params: TSearchParams) -> List[Vacancy]:
        """Получает все вакансии."""
        pass