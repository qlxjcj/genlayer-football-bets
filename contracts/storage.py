# { "Depends": "py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6" }
from genlayer import *


class SimpleStorage(gl.Contract):
    data: TreeMap[Address, str]

    def __init__(self):
        pass

    @gl.public.view
    def get(self, addr: Address) -> str:
        return self.data.get(addr, "")

    @gl.public.write
    def set(self, value: str):
        self.data[gl.message.sender_address] = value
