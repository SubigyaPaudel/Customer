import grpc
import IXBrokerCustomer_pb2
import IXBrokerCustomer_pb2_grpc
import Burger_pb2
import Pizza_pb2
import Pasta_pb2

with grpc.insecure_channel("localhost:6001") as channel:
    stub = IXBrokerCustomer_pb2_grpc.IXNegotiationStub(channel)

    burger_request = IXBrokerCustomer_pb2.UNegotiationRequest(
        burger=Burger_pb2.Burger(
            patties=[Burger_pb2.Burger.Patty.beef],
            sauces=[Burger_pb2.Burger.Sauce.ketchup],
            toppings=[
                Burger_pb2.Burger.Toppings.tomato,
                Burger_pb2.Burger.Toppings.pickle,
            ],
            bun=Burger_pb2.Burger.Bun.brioche,
        ),
        expectedPrice=20.0,
    )

    pizza_request = IXBrokerCustomer_pb2.UNegotiationRequest(
        pizza=Pizza_pb2.Pizza(
            diameter=12.0,
            sauce=Pizza_pb2.Pizza.PizzaSauce.tomato,
            toppings=[
                Pizza_pb2.Pizza.Toppings.mozzarella,
                Pizza_pb2.Pizza.Toppings.salami,
                Pizza_pb2.Pizza.Toppings.basil,
            ],
        ),
        expectedPrice=75.0,
    )

    pasta_request = IXBrokerCustomer_pb2.UNegotiationRequest(
        pasta=Pasta_pb2.Pasta(
            pasta=Pasta_pb2.Pasta.PastaType.Spaghetti,
            sauce=Pasta_pb2.Pasta.Sauce.Tomato,
            embellishments=[
                Pasta_pb2.Pasta.Embellishments.Bacon,
                Pasta_pb2.Pasta.Embellishments.Parmesan,
            ],
        ),
        expectedPrice=15.0,
    )

    for name, request in [
        ("burger", burger_request),
        ("pizza", pizza_request),
        ("pasta", pasta_request),
    ]:
        try:
            response = stub.NegotiateCommodity(request, timeout=5)
            print(
                f"{name.capitalize()} -> request_id={response.requestId}, "
                f"deal_possible={response.dealPossible}, "
                f"extra_needed={response.extraFundNeeded}"
            )
        except grpc.RpcError as exc:
            print(f"Failed to negotiate {name}: {exc.code().name} - {exc.details()}")
