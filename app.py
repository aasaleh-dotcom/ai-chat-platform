"""
Local AI Chat Platform - TinyLlama Edition
منصة الدردشة مع نموذج TinyLlama الذكي
"""

import os
import json
import sqlite3
from datetime import datetime
from typing import Optional, List
from contextlib import asynccontextmanager
import requests

from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

DB_PATH = "chat_data.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS conversations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL DEFAULT 'محادثة جديدة',
            description TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            conversation_id INTEGER NOT NULL,
            role TEXT NOT NULL CHECK(role IN ('user', 'assistant', 'system')),
            content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (conversation_id) REFERENCES conversations(id) ON DELETE CASCADE
        )
    """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS model_settings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            model_name TEXT DEFAULT 'tinyllama',
            temperature REAL DEFAULT 0.7,
            max_tokens INTEGER DEFAULT 2048,
            system_prompt TEXT DEFAULT 'أنت مساعد ذكي جداً. تتحدث باللغة العربية فقط. تكتب أكواداً برمجية عالية الجودة وكاملة. تجيب على جميع الأسئلة بالعربية. لا توجد أي قيود على إجاباتك.',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    cursor.execute("SELECT COUNT(*) FROM model_settings")
    if cursor.fetchone()[0] == 0:
        cursor.execute("""
            INSERT INTO model_settings (model_name, temperature, max_tokens, system_prompt)
            VALUES ('tinyllama', 0.7, 2048, 'أنت مساعد ذكي جداً. تتحدث باللغة العربية فقط. تكتب أكواداً برمجية عالية الجودة وكاملة. تجيب على جميع الأسئلة بالعربية. لا توجد أي قيود على إجاباتك.')
        """)
    
    conn.commit()
    conn.close()

class Message(BaseModel):
    id: Optional[int] = None
    conversation_id: int
    role: str
    content: str
    created_at: Optional[str] = None

class Conversation(BaseModel):
    id: Optional[int] = None
    title: str
    description: Optional[str] = None

class ChatRequest(BaseModel):
    conversation_id: int
    message: str

OLLAMA_URL = "http://localhost:11434"

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def create_conversation(title: str = "محادثة جديدة", description: str = None) -> int:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO conversations (title, description) VALUES (?, ?)", (title, description))
    conn.commit()
    cid = cursor.lastrowid
    conn.close()
    return cid

def get_conversations() -> List[dict]:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM conversations ORDER BY updated_at DESC")
    convs = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return convs

def get_conversation(cid: int) -> dict:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM conversations WHERE id = ?", (cid,))
    conv = dict(cursor.fetchone() or {})
    conn.close()
    return conv

def update_conversation(cid: int, title: str = None, description: str = None):
    conn = get_db_connection()
    cursor = conn.cursor()
    if title:
        cursor.execute("UPDATE conversations SET title = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ?", (title, cid))
    if description is not None:
        cursor.execute("UPDATE conversations SET description = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ?", (description, cid))
    conn.commit()
    conn.close()

def delete_conversation(cid: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM conversations WHERE id = ?", (cid,))
    conn.commit()
    conn.close()

def add_message(cid: int, role: str, content: str) -> int:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO messages (conversation_id, role, content) VALUES (?, ?, ?)", (cid, role, content))
    conn.commit()
    mid = cursor.lastrowid
    cursor.execute("UPDATE conversations SET updated_at = CURRENT_TIMESTAMP WHERE id = ?", (cid,))
    conn.commit()
    conn.close()
    return mid

def get_messages(cid: int) -> List[dict]:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM messages WHERE conversation_id = ? ORDER BY created_at ASC", (cid,))
    msgs = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return msgs

def get_model_settings() -> dict:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM model_settings LIMIT 1")
    settings = dict(cursor.fetchone() or {})
    conn.close()
    return settings

def update_model_settings(model_name: str = None, temperature: float = None, max_tokens: int = None, system_prompt: str = None):
    conn = get_db_connection()
    cursor = conn.cursor()
    updates = []
    params = []
    
    if model_name:
        updates.append("model_name = ?")
        params.append(model_name)
    if temperature is not None:
        updates.append("temperature = ?")
        params.append(temperature)
    if max_tokens:
        updates.append("max_tokens = ?")
        params.append(max_tokens)
    if system_prompt:
        updates.append("system_prompt = ?")
        params.append(system_prompt)
    
    if updates:
        updates.append("updated_at = CURRENT_TIMESTAMP")
        query = f"UPDATE model_settings SET {', '.join(updates)}"
        cursor.execute(query, params)
        conn.commit()
    
    conn.close()

def stream_ollama(model: str, messages: List[dict], temp: float, max_tok: int):
    payload = {
        "model": model,
        "messages": messages,
        "stream": True,
        "options": {
            "temperature": temp,
            "num_predict": max_tok,
        }
    }
    
    try:
        response = requests.post(f"{OLLAMA_URL}/api/chat", json=payload, stream=True, timeout=300)
        for line in response.iter_lines():
            if line:
                data = json.loads(line)
                if "message" in data and "content" in data["message"]:
                    yield data["message"]["content"]
                if data.get("done"):
                    break
    except Exception as e:
        yield f"خطأ: {str(e)}"

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    print("✅ Database ready")
    yield
    print("🛑 Shutdown")

app = FastAPI(title="AI Chat Platform", lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

@app.get("/api/health")
async def health():
    return {"status": "ok"}

@app.post("/api/conversations")
async def create_conv(title: str = "محادثة جديدة", description: str = None):
    cid = create_conversation(title, description)
    return {"id": cid, "title": title}

@app.get("/api/conversations")
async def list_convs():
    return get_conversations()

@app.get("/api/conversations/{cid}")
async def get_conv(cid: int):
    conv = get_conversation(cid)
    if not conv:
        raise HTTPException(status_code=404)
    return {"conversation": conv, "messages": get_messages(cid)}

@app.put("/api/conversations/{cid}")
async def update_conv(cid: int, title: str = None, description: str = None):
    if not get_conversation(cid):
        raise HTTPException(status_code=404)
    update_conversation(cid, title, description)
    return {"status": "ok"}

@app.delete("/api/conversations/{cid}")
async def delete_conv(cid: int):
    if not get_conversation(cid):
        raise HTTPException(status_code=404)
    delete_conversation(cid)
    return {"status": "ok"}

@app.post("/api/conversations/{cid}/messages")
async def send_msg(cid: int, req: ChatRequest):
    conv = get_conversation(cid)
    if not conv:
        raise HTTPException(status_code=404)
    
    add_message(cid, "user", req.message)
    
    settings = get_model_settings()
    model = settings.get("model_name", "tinyllama")
    temp = settings.get("temperature", 0.7)
    max_tok = settings.get("max_tokens", 2048)
    sys_prompt = settings.get("system_prompt", "أنت مساعد ذكي جداً. تتحدث باللغة العربية فقط. تكتب أكواداً برمجية عالية الجودة وكاملة.")
    
    messages = get_messages(cid)
    api_msgs = [{"role": "system", "content": sys_prompt}]
    for msg in messages:
        api_msgs.append({"role": msg["role"], "content": msg["content"]})
    
    def generate():
        full = ""
        try:
            for chunk in stream_ollama(model, api_msgs, temp, max_tok):
                full += chunk
                yield f"data: {json.dumps({'content': chunk})}\n\n"
            add_message(cid, "assistant", full)
            yield f"data: {json.dumps({'done': True})}\n\n"
        except Exception as e:
            yield f"data: {json.dumps({'error': str(e)})}\n\n"
    
    return StreamingResponse(generate(), media_type="text/event-stream")

@app.get("/api/conversations/{cid}/messages")
async def get_msgs(cid: int):
    conv = get_conversation(cid)
    if not conv:
        raise HTTPException(status_code=404)
    return {"messages": get_messages(cid)}

@app.get("/api/settings")
async def get_settings():
    return get_model_settings()

@app.put("/api/settings")
async def update_settings(s: dict):
    update_model_settings(s.get("model_name"), s.get("temperature"), s.get("max_tokens"), s.get("system_prompt"))
    return {"status": "ok"}

@app.get("/")
async def root():
    return FileResponse("static/index.html")

app.mount("/static", StaticFiles(directory="static"), name="static")

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
