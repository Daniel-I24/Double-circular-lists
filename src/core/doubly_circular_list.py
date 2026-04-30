"""Doubly circular linked list."""
from __future__ import annotations
from dataclasses import dataclass
from typing import Generic, Iterator, Optional, TypeVar

T = TypeVar("T")

@dataclass
class Node(Generic[T]):
    value: T
    next: Optional["Node[T]"] = None
    prev: Optional["Node[T]"] = None

class DoublyCircularList(Generic[T]):
    """Doubly circular linked list."""
    def __init__(self) -> None:
        self._head: Optional[Node[T]] = None
        self._size = 0
    
    def is_empty(self) -> bool:
        return self._head is None
    
    def size(self) -> int:
        return self._size
    
    def insert_at_start(self, value: T) -> None:
        self._validate_value(value)
        if self.is_empty():
            return self._insert_first_node(value)
        tail = self._head.prev
        new_node = Node(value=value, next=self._head, prev=tail)
        self._head.prev, tail.next, self._head = new_node, new_node, new_node
        self._size += 1
    
    def insert_at_end(self, value: T) -> None:
        self._validate_value(value)
        if self.is_empty():
            return self._insert_first_node(value)
        tail = self._head.prev
        new_node = Node(value=value, next=self._head, prev=tail)
        tail.next, self._head.prev = new_node, new_node
        self._size += 1
    
    def insert_after(self, target: T, value: T) -> bool:
        self._validate_value(value)
        target_node = self._find_node(target)
        if target_node is None:
            return False
        next_node = target_node.next
        new_node = Node(value=value, prev=target_node, next=next_node)
        target_node.next, next_node.prev = new_node, new_node
        self._size += 1
        return True
    
    def insert_before(self, target: T, value: T) -> bool:
        self._validate_value(value)
        target_node = self._find_node(target)
        if target_node is None:
            return False
        prev_node = target_node.prev
        new_node = Node(value=value, prev=prev_node, next=target_node)
        prev_node.next, target_node.prev = new_node, new_node
        if target_node == self._head:
            self._head = new_node
        self._size += 1
        return True
    
    def delete_first(self) -> Optional[T]:
        if self.is_empty():
            return None
        if self._size == 1:
            value, self._head, self._size = self._head.value, None, 0
            return value
        tail, next_head, value = self._head.prev, self._head.next, self._head.value
        tail.next, next_head.prev, self._head = next_head, tail, next_head
        self._size -= 1
        return value
    
    def delete_last(self) -> Optional[T]:
        if self.is_empty():
            return None
        if self._size == 1:
            return self.delete_first()
        tail, new_tail = self._head.prev, self._head.prev.prev
        new_tail.next, self._head.prev = self._head, new_tail
        self._size -= 1
        return tail.value
    
    def delete_by_value(self, target: T) -> bool:
        target_node = self._find_node(target)
        if target_node is None:
            return False
        if self._size == 1:
            self._head, self._size = None, 0
            return True
        prev_node, next_node = target_node.prev, target_node.next
        prev_node.next, next_node.prev = next_node, prev_node
        if target_node == self._head:
            self._head = next_node
        self._size -= 1
        return True
    
    def search(self, target: T) -> bool:
        return self._find_node(target) is not None
    
    def traverse_forward(self) -> list[T]:
        return [node.value for node in self._iterate_nodes()]
    
    def traverse_backward(self) -> list[T]:
        if self.is_empty():
            return []
        values, current = [], self._head.prev
        for _ in range(self._size):
            values.append(current.value)
            current = current.prev
        return values
    
    def reverse(self) -> None:
        if self.is_empty() or self._size == 1:
            return
        for node in self._iterate_nodes():
            node.next, node.prev = node.prev, node.next
        self._head = self._head.next
    
    def clear(self) -> None:
        self._head, self._size = None, 0
    
    def _insert_first_node(self, value: T) -> None:
        node = Node(value=value)
        node.next, node.prev, self._head, self._size = node, node, node, 1
    
    def _find_node(self, target: T) -> Optional[Node[T]]:
        for node in self._iterate_nodes():
            if node.value == target:
                return node
        return None
    
    def _iterate_nodes(self) -> Iterator[Node[T]]:
        if self.is_empty():
            return
        current = self._head
        for _ in range(self._size):
            yield current
            current = current.next
    
    @staticmethod
    def _validate_value(value: T) -> None:
        if value is None:
            raise ValueError("El valor no puede ser None.")
        if isinstance(value, str) and value.strip() == "":
            raise ValueError("El valor no puede estar vacío.")
