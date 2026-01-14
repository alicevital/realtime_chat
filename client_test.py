import asyncio
import websockets
import json
from enum import Enum
import secrets

class CommandChoices(int, Enum):
    REGISTER = 0
    LOGIN = 1
    GET_USER = 2
    JOIN_GLOBAL = 3
    JOIN_ROOM = 4
    GET_ROOM = 5

def register():
    pass

def login():
    pass

def get_user():
    pass

def join_global():
    pass

def join_room():
    pass

def get_room():
    pass

async def send_messages(websocket):
    '''
        Enviar menu e lista de comandos
        Adicionar ifs para cada comando e chamar a função referente
    '''
    pass