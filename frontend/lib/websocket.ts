const API_WS = (process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000")
  .replace(/^https/, "wss")
  .replace(/^http/, "ws");

export type PipelineEvent = 
  | { type: "AGENT_START"; agent: string; payload: object }
  | { type: "AGENT_COMPLETE"; agent: string; payload: object }
  | { type: "REPORT_COMPLETE"; report_id: string; report: Record<string, unknown> }
  | { type: "error"; detail: string };

export function connectPipelineWebSocket(
  idea: string,
  onEvent: (event: PipelineEvent) => void
): WebSocket {
  const ws = new WebSocket(`${API_WS}/api/ws/generate`);
  ws.onopen = () => {
    ws.send(JSON.stringify({ idea }));
  };
  ws.onmessage = (e) => {
    try {
      const data = JSON.parse(e.data as string) as PipelineEvent;
      onEvent(data);
    } catch {
      onEvent({ type: "error", detail: "Invalid message" });
    }
  };
  ws.onerror = () => {
    onEvent({ type: "error", detail: "WebSocket connection failed. Check backend URL." });
  };
  return ws;
}
