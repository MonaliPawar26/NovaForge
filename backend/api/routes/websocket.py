"""WebSocket endpoint for real-time pipeline progress."""
import asyncio
import json
import queue
import uuid

from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from orchestrator.agent_orchestrator import AgentOrchestrator

router = APIRouter()


@router.websocket("/ws/generate")
async def websocket_generate(websocket: WebSocket):
    """WebSocket: client sends {idea}, receives AGENT_START/AGENT_COMPLETE in real-time, then final report."""
    await websocket.accept()

    try:
        data = await websocket.receive_text()
        payload = json.loads(data)
        idea = (payload.get("idea") or "").strip()
        if len(idea) < 10:
            await websocket.send_json({"type": "error", "detail": "Idea must be at least 10 characters"})
            await websocket.close()
            return

        report_id = str(uuid.uuid4())
        events_queue: queue.Queue = queue.Queue()

        def on_progress(event: str, agent_name: str, pl: dict):
            events_queue.put({"type": event, "agent": agent_name, "payload": pl})

        def run_pipeline():
            orch = AgentOrchestrator(on_progress=on_progress)
            return orch.execute(idea)

        report_result: dict = {}
        pipeline_done = asyncio.Event()

        async def event_consumer():
            while not pipeline_done.is_set() or not events_queue.empty():
                try:
                    msg = events_queue.get_nowait()
                    await websocket.send_json(msg)
                except queue.Empty:
                    await asyncio.sleep(0.15)

        async def run_pipeline_task():
            result = await asyncio.get_event_loop().run_in_executor(None, run_pipeline)
            report_result["report"] = result
            report_result["report_id"] = report_id
            pipeline_done.set()

        consumer = asyncio.create_task(event_consumer())
        await run_pipeline_task()
        await asyncio.sleep(0.5)
        consumer.cancel()
        try:
            await consumer
        except asyncio.CancelledError:
            pass

        await websocket.send_json({
            "type": "REPORT_COMPLETE",
            "report_id": report_result["report_id"],
            "report": report_result["report"],
        })

    except WebSocketDisconnect:
        pass
    except json.JSONDecodeError:
        await websocket.send_json({"type": "error", "detail": "Invalid JSON"})
    except Exception as e:
        await websocket.send_json({"type": "error", "detail": str(e)})
    finally:
        try:
            await websocket.close()
        except Exception:
            pass
