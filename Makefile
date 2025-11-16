# source /home/ppp/.cache/pypoetry/virtualenvs/order-8fBYFAGN-py3.10/bin/activate
generate:
	python -m grpc_tools.protoc -I./protos --python_out=./order --pyi_out=./order --grpc_python_out=./order ./protos/order.proto
run server:
	python order/order_server.py
makemigrations:
	alembic init migrations
pg_up:
	sudo docker-compose -f docker-compose.local.yaml up
pg_exec:
	sudo docker exec -it order_db bash

# alembic revision --autogenerate -m "Added account table"
# psql -U pedro -d orders_db
