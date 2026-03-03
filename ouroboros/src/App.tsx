import { useState, useEffect } from "react";
import "./App.css";

function App() {
  const [ollamaStatus, setOllamaStatus] = useState<"checking" | "connected" | "disconnected">("checking");
  const [backendStatus, setBackendStatus] = useState<"checking" | "connected" | "disconnected">("checking");

  useEffect(() => {
    // Check if Ollama is running locally
    const checkOllama = async () => {
      try {
        const res = await fetch("http://localhost:11434/");
        if (res.ok) {
          setOllamaStatus("connected");
        } else {
          setOllamaStatus("disconnected");
        }
      } catch (error) {
        setOllamaStatus("disconnected");
      }
    };

    // Check if Python Backend is running
    const checkBackend = async () => {
      try {
         // In production (Sidecar), this URL might be dynamic,
         // but for local dev we assume FastAPI is on 8000
        const res = await fetch("http://127.0.0.1:8000/health");
        if (res.ok) {
           setBackendStatus("connected");
        } else {
           setBackendStatus("disconnected");
        }
      } catch (error) {
        setBackendStatus("disconnected");
      }
    };

    checkOllama();
    checkBackend();

    // Poll every 5 seconds for status changes
    const interval = setInterval(() => {
       checkOllama();
       checkBackend();
    }, 5000);

    return () => clearInterval(interval);
  }, []);

  return (
    <div className="min-h-screen bg-slate-900 text-slate-200 flex flex-col w-full p-8 font-mono">
      <header className="mb-12 border-b border-slate-700 pb-4">
        <h1 className="text-4xl font-bold text-emerald-400 tracking-wider">PROJECT OUROBOROS</h1>
        <p className="text-slate-400 mt-2 text-sm">Meta-Recursive Agent Framework • Local MVP</p>
      </header>

      <main className="flex-grow flex flex-col gap-8">

        {/* Connection Shield */}
        <section className="bg-slate-800 p-6 rounded-lg border border-slate-700 shadow-xl">
           <h2 className="text-2xl font-semibold mb-6 flex items-center gap-2">
             <span className="text-emerald-500">⚡</span> System Status
           </h2>

           <div className="grid grid-cols-1 md:grid-cols-2 gap-6">

              {/* Ollama Status */}
              <div className="bg-slate-900 p-4 rounded border border-slate-800 flex flex-col">
                 <div className="flex justify-between items-center mb-4">
                    <span className="font-semibold text-lg">Ollama Engine</span>
                    {ollamaStatus === "checking" && <span className="text-yellow-400 text-sm animate-pulse">Checking...</span>}
                    {ollamaStatus === "connected" && <span className="text-emerald-400 text-sm font-bold bg-emerald-400/10 px-2 py-1 rounded">CONNECTED</span>}
                    {ollamaStatus === "disconnected" && <span className="text-rose-400 text-sm font-bold bg-rose-400/10 px-2 py-1 rounded">OFFLINE</span>}
                 </div>

                 {ollamaStatus === "disconnected" ? (
                   <div className="text-sm text-slate-400 mt-auto">
                     <p className="mb-2">Ollama is not responding on port 11434.</p>
                     <p>Please ensure Ollama is installed and running locally.</p>
                     <a href="https://ollama.com/download" target="_blank" rel="noreferrer" className="mt-4 inline-block bg-emerald-600 hover:bg-emerald-500 text-white font-semibold py-2 px-4 rounded transition-colors">
                       Download Ollama
                     </a>
                   </div>
                 ) : (
                   <div className="text-sm text-slate-400 mt-auto">
                     <p className="text-emerald-500">✓ Ready for inference.</p>
                     <p className="mt-1">Recommended Models: `llama3`, `mistral`</p>
                   </div>
                 )}
              </div>

               {/* Python Backend Status */}
               <div className="bg-slate-900 p-4 rounded border border-slate-800 flex flex-col">
                 <div className="flex justify-between items-center mb-4">
                    <span className="font-semibold text-lg">Python Sidecar</span>
                    {backendStatus === "checking" && <span className="text-yellow-400 text-sm animate-pulse">Checking...</span>}
                    {backendStatus === "connected" && <span className="text-emerald-400 text-sm font-bold bg-emerald-400/10 px-2 py-1 rounded">CONNECTED</span>}
                    {backendStatus === "disconnected" && <span className="text-rose-400 text-sm font-bold bg-rose-400/10 px-2 py-1 rounded">OFFLINE</span>}
                 </div>

                 {backendStatus === "disconnected" ? (
                   <div className="text-sm text-slate-400 mt-auto">
                     <p>The FastAPI backend is not reachable.</p>
                     <p className="mt-1 text-xs">(If running in dev mode, start `uvicorn main:app`)</p>
                   </div>
                 ) : (
                   <div className="text-sm text-slate-400 mt-auto">
                     <p className="text-emerald-500">✓ LangGraph active.</p>
                   </div>
                 )}
              </div>

           </div>
        </section>

        {/* Placeholder for Tri-Agent UI */}
        <section className="bg-slate-800 p-6 rounded-lg border border-slate-700 shadow-xl opacity-50 pointer-events-none">
           <h2 className="text-2xl font-semibold mb-4 text-slate-500">Terminal (Awaiting Systems)</h2>
           <div className="h-64 bg-slate-950 rounded p-4 font-mono text-sm text-emerald-600 overflow-y-auto">
              <p>{">"} initializing ouroboros core...</p>
              <p>{">"} awaiting node connections...</p>
           </div>
        </section>

      </main>
    </div>
  );
}

export default App;
