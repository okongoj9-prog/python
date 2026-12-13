
from fastapi import FastAPI, Websocket,
    WebSocketDisconnent
from fastapi.responses import FileResponse
import uvicorn


api = FastAPI()
clients = []

@api.get("/")
def page():
    return FileResponse("chat.html")

@api.websocket("/chat")
async def chat(ws: WebSocket):
    await ws.accept()
    clients.append(ws)
    try:
        while True:
            text = await ws.receive_text()
            for client in clients:
                await client.send_text(text)
    except WebSocketDisconnent:
        clients.remove(ws)

uvicorn.run(api)