from typing import Any, Dict

from fastapi import Request
from fastapi.templating import Jinja2Templates
from jinja2 import pass_context


@pass_context
def urlx_for(context: Dict, name: str, **path_params: Any) -> str:
    """Обновляет url для получения шаблона страницы при проксировании.

    Args:
        context (Dict): Jinja2 контекст
        name (str): Наименование роута

    Returns:
        str: Сгенерированный url с учётом проксирования
    """
    request: Request = context['request']
    http_url = request.url_for(name, **path_params)
    if scheme := request.headers.get('x-forwarded-proto'):
        return http_url.replace(scheme=scheme)
    return http_url


templates = Jinja2Templates(directory='src/templates')
templates.env.globals['url_for'] = urlx_for