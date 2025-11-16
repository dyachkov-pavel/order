from concurrent import futures
import grpc
import order_pb2
import order_pb2_grpc

from db.database import get_session
from service.order_service import OrderService
from repository.order.postgres_repository import PostgresOrderRepository


class OrderServiceServicer(order_pb2_grpc.OrderServiceServicer):
    def __init__(self, order_service: OrderService):
        self.order_service = order_service

    def CreateOrder(self, request: order_pb2.CreateOrderRequest, context):
        order = self.order_service.create_order(
            user_id=request.user_id,
            restaurant_id=request.restaurant_id,
            items=[
                {"id": item.id, "quantity": item.quantity} for item in request.items
            ],
        )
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
    session = next(get_session())
    repository = PostgresOrderRepository(session=session)
    order_service = OrderService(repository=repository)
    order_pb2_grpc.add_OrderServiceServicer_to_server(
        OrderServiceServicer(order_service=order_service), server
    )
    server.add_insecure_port("[::]:50051")
    server.start()
    server.wait_for_termination()


if __name__ == "__main__":
    serve()
