
import tornado.ioloop
import tornado.web
import tornado.websocket
import asyncio
import random

fruits = [
    "Apple",
    "Banana",
    "Orange",
    "Mango",
    "Grapes",
    "Watermelon",
    "Pineapple"
]

clients = set()


class WebSocketHandler(tornado.websocket.WebSocketHandler):
    def open(self):
        print("Client connected")
        clients.add(self)

    def on_close(self):
        print("Client disconnected")
        clients.discard(self)


async def send_fruits():
    while True:
        fruit = random.choice(fruits)

        print("Sending fruit:", fruit)

        for client in list(clients):
            try:
                client.write_message(fruit)
            except tornado.websocket.WebSocketClosedError:
                clients.discard(client)

        await asyncio.sleep(3)


def make_app():
    return tornado.web.Application([
        (r"/ws", WebSocketHandler),
    ])


if __name__ == "__main__":
    app = make_app()
    app.listen(8888)

    print("WebSocket server started at ws://localhost:8888/ws")

    tornado.ioloop.IOLoop.current().spawn_callback(send_fruits)
    tornado.ioloop.IOLoop.current().start()
