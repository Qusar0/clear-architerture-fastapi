import abc

from src.vacancies.domain.interfaces.vacancy_repo import IVacancyRepository


class IVacancyUnitOfWork(abc.ABC):
    """
    Интерфейс шаблона «UnitOfWork» для транзакционных операций с вакансиями.

    Обеспечивает ограниченный доступ к репозиторию вакансий и обеспечивает согласованность
    благодаря семантике фиксации/отката.
    """

    vacancies: IVacancyRepository

    async def __aenter__(self):
        """Вход в контекстный менеджер."""
        return self

    async def __aexit__(self):
        """Выход из контекстного менеджера и откат несохранённых действий."""
        return self.rollback()

    async def commit(self):
        """Сохраняет все изменения."""
        await self._commit()

    @abc.abstractmethod
    async def _commit(self):
        """Реализация сохранения всех действий"""
        pass

    @abc.abstractmethod
    async def rollback(self):
        """Откат всех действий."""
        pass
