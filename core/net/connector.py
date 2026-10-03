import grpc

import command_pb2
import command_pb2_grpc
example_msg = (
    version = 0,
    tg_id = '0',
    command = 'hello',
    args = {}
    )
class Connector:
    def __init__(self, host: str, port: str):
        addres = host + ':' + port
        self.chanel = grpc.insecure_channel(addres)
        self.stub = command_pb2_grpc.CommandServiceStub
    
    def send(self, pack):
        message = command_pb2.Command(pack)
        response = self.stub.CheckCommand(message)
        return response
    
connector = Connector()