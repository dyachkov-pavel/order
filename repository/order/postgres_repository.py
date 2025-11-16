import uuid
from typing import List, Optional
from sqlalchemy.orm import Session
from repository.order.base import OrderBaseRepository
from db.models import Order, OrderStatus


class PostgresOrderRepository(OrderBaseRepository):
    def __init__(self, session: Session):
        self.session = session

    def get_by_id(self, order_id: str) -> Optional[Order]:
        return self.session.query(Order).filter(Order.id == order_id).first()

    def create_order(
        self,
        user_id: str,
        restaurant_id: str,
        items: List[dict],
        status: OrderStatus = OrderStatus.PENDING,
    ) -> Order:
        order = Order(
            id=str(uuid.uuid4()),
            user_id=user_id,
            restaurant_id=restaurant_id,
            items=items,
            status=status,
        )
        self.session.add(order)
        self.session.commit()
        self.session.refresh(order)
        return order
