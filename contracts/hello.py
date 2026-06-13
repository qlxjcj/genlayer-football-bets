# { "Depends": "py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6" }
from genlayer import *


class HelloGenLayer(gl.Contract):
    message: str

    def __init__(self):
        self.message = "Hello from GenLayer!"

    @gl.public.view
    def get_message(self) -> str:
        return self.message

    @gl.public.write
    def set_message(self, new_message: str):
        self.message = new_message
