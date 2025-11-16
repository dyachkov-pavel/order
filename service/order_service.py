from repository.order.base import OrderBaseRepository
from typing import Optional, List
from db.models import Order, OrderStatus


class OrderService:
    def __init__(self, repository: OrderBaseRepository):
        self.repository = repository

    def get_order_by_id(self, order_id: str) -> Optional[Order]:
        return self.repository.get_by_id(order_id)

    def create_order(
        self,
        user_id: str,
        restaurant_id: str,
        items: List[dict],
        status: OrderStatus = OrderStatus.PENDING,
    ) -> Order:
        order = self.repository.create_order(user_id, restaurant_id, items, status)
        return order
