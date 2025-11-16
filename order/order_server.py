import uuid
from concurrent import futures
import grpc
import order_pb2
import order_pb2_grpc

from db.database import get_context_session
from db.models import Order, OrderStatus, Status


class OrderServiceServicer(order_pb2_grpc.OrderServiceServicer):
    def CreateOrder(self, request: order_pb2.CreateOrderRequest, context):
        with get_context_session() as session:
            status = (
                session.query(Status).filter(Status.name == OrderStatus.PENDING).first()
            )
            status_id = status.id
            order = Order(
                id=str(uuid.uuid4()),
                user_id=request.user_id,
                restaurant_id=request.restaurant_id,
                items=[
                    {"id": item.id, "quantity": item.quantity} for item in request.items
                ],
                status_id=status_id,
            )
            session.add(order)
            session.commit()
            session.refresh(order)
            # TODO: outbox? add message to kafka to further process, start saga from kafka?
            response = order_pb2.CreateOrderResponse(
                order_id=order.id, status=order_pb2.Status.STATUS_PENDING
            )
            return response

    def CancelOrder(self, request, context):
        pass

    def GetOrderInfo(self, request, context):
        pass


def serve():
    print("Starting server")
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    order_pb2_grpc.add_OrderServiceServicer_to_server(OrderServiceServicer(), server)
    server.add_insecure_port("[::]:50051")
    server.start()
    server.wait_for_termination()


if __name__ == "__main__":
    serve()
