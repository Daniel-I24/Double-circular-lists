"""Controller for list operations."""
from __future__ import annotations
from dataclasses import dataclass
from .doubly_circular_list import DoublyCircularList

@dataclass
class OperationResult:
    success: bool
    message: str

class ListController:
    """Orchestrates list operations."""
    def __init__(self) -> None:
        self._list = DoublyCircularList[str]()
        self._operation_count = 0
    
    @property
    def operation_count(self) -> int:
        return self._operation_count
    
    @property
    def list_size(self) -> int:
        return self._list.size()
    
    def insert_start(self, value: str) -> OperationResult:
        try:
            self._list.insert_at_start(value)
            self._operation_count += 1
            return OperationResult(True, "Alarma agregada al inicio.")
        except ValueError as e:
            return OperationResult(False, str(e))
    
    def insert_end(self, value: str) -> OperationResult:
        try:
            self._list.insert_at_end(value)
            self._operation_count += 1
            return OperationResult(True, "Alarma agregada al final.")
        except ValueError as e:
            return OperationResult(False, str(e))
    
    def insert_after(self, target: str, value: str) -> OperationResult:
        try:
            if not self._list.insert_after(target, value):
                return OperationResult(False, "No se encontró la alarma objetivo.")
            self._operation_count += 1
            return OperationResult(True, "Alarma insertada después.")
        except ValueError as e:
            return OperationResult(False, str(e))
    
    def insert_before(self, target: str, value: str) -> OperationResult:
        try:
            if not self._list.insert_before(target, value):
                return OperationResult(False, "No se encontró la alarma objetivo.")
            self._operation_count += 1
            return OperationResult(True, "Alarma insertada antes.")
        except ValueError as e:
            return OperationResult(False, str(e))
    
    def delete_first(self) -> OperationResult:
        deleted = self._list.delete_first()
        if deleted is None:
            return OperationResult(False, "No hay alarmas.")
        self._operation_count += 1
        return OperationResult(True, f"Eliminada: {deleted}")
    
    def delete_last(self) -> OperationResult:
        deleted = self._list.delete_last()
        if deleted is None:
            return OperationResult(False, "No hay alarmas.")
        self._operation_count += 1
        return OperationResult(True, f"Eliminada: {deleted}")
    
    def delete_value(self, value: str) -> OperationResult:
        if not self._list.delete_by_value(value):
            return OperationResult(False, "No se encontró la alarma.")
        self._operation_count += 1
        return OperationResult(True, f"Eliminada: {value}")
    
    def search_value(self, value: str) -> OperationResult:
        exists = self._list.search(value)
        return OperationResult(exists, f"'{value}' {'existe' if exists else 'no existe'}.")
    
    def reverse_list(self) -> OperationResult:
        if self._list.size() <= 1:
            return OperationResult(False, "Se necesitan al menos 2 alarmas.")
        self._list.reverse()
        self._operation_count += 1
        return OperationResult(True, "Lista invertida.")
    
    def clear_list(self) -> OperationResult:
        if self._list.is_empty():
            return OperationResult(False, "La lista ya está vacía.")
        self._list.clear()
        self._operation_count += 1
        return OperationResult(True, "Todas las alarmas eliminadas.")
    
    def view_forward(self) -> list[str]:
        return self._list.traverse_forward()
    
    def view_backward(self) -> list[str]:
        return self._list.traverse_backward()
