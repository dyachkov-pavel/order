from abc import ABC, abstractmethod
from typing import Optional, List
from db.models import Order, OrderStatus


class OrderBaseRepository(ABC):
    @abstractmethod
    def get_by_id(self, order_id: str) -> Optional[Order]:
        pass

    @abstractmethod
    def create_order(
        self,
        user_id: str,
        restaurant_id: str,
        items: List[dict],
        status: OrderStatus = OrderStatus.PENDING,
    ) -> Order:
        pass
