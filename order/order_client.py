import random
import uuid

import grpc
import order_pb2
import order_pb2_grpc


def generate_uuid():
    return str(uuid.uuid4())


def create_order(stub: order_pb2_grpc.OrderServiceStub):
    request = order_pb2.CreateOrderRequest(
        user_id=generate_uuid(),
        restaurant_id=str(random.randint(1, 10000)),
        items=[
            order_pb2.Item(
                id=str(random.randint(1, 500)), quantity=random.randint(1, 10)
            ),
            order_pb2.Item(
                id=str(random.randint(1, 500)), quantity=random.randint(1, 10)
            ),
        ],
    )
    response: order_pb2.CreateOrderResponse = stub.CreateOrder(request)
    print(response.order_id)
    print(response.status)


def run():
    with grpc.insecure_channel("localhost:50051") as channel:
        stub = order_pb2_grpc.OrderServiceStub(channel)
        print("-------------- CreateOrder --------------")
        create_order(stub)


if __name__ == "__main__":
    run()
