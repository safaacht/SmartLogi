import math 
from typing import Generic, TypeVar

from fastapi import Query
from pydantic import BaseModel

T = TypeVar("T")


class PageParams:
    """Pamètres ?page=1&size=20, lus depuis l'URL."""

    def __init__(
            self,
            page: int =Query(1, ge=1, description = "Numéro de page (à partir de 1)"),
            size: int = Query(20, ge=1, le=100, description="Éléments par page"),
            ):
        self.page = page
        self.size = size


    @property
    def offset(self) -> int:
            return (self.page - 1) * self.size



class Page(BaseModel, Generic[T]):
    """Format de pagination unique pour toute l'API."""

    items: list[T]
    total: int
    page: int
    size: int
    pages: int


def build_page(items: list, total: int, params: PageParams) -> Page:
    return Page(
        items=items,
        total=total,
        page=params.page,
        size=params.size,
        pages=math.ceil(total / params.size) if total else 0,
    )        