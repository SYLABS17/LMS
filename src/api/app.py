from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import Response
from pydantic import BaseModel

from src.foundry.client import FoundryClient
from src.voice.speech import SpeechService

app = FastAPI(title="LMS")
foundry = FoundryClient()
speech = SpeechService()


class QueryRequest(BaseModel):
    prompt: str


class QueryResponse(BaseModel):
    answer: str


class SynthesizeRequest(BaseModel):
    text: str


@app.post("/api/v1/query", response_model=QueryResponse)
def query(req: QueryRequest) -> QueryResponse:
    return QueryResponse(answer=foundry.query(req.prompt))


@app.post("/api/v1/synthesize")
def synthesize(req: SynthesizeRequest) -> Response:
    audio = speech.synthesize(req.text)
    return Response(content=audio, media_type="audio/wav")


@app.websocket("/ws/voice")
async def voice(ws: WebSocket) -> None:
    await ws.accept()
    try:
        while True:
            audio = await ws.receive_bytes()
            transcript = speech.transcribe(audio)
            answer = speech.synthesize(foundry.query(transcript))
            await ws.send_bytes(answer)
    except WebSocketDisconnect:
        return
