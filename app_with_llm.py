"""
Local AI Chat Platform - FastAPI Backend with Built-in LLM
A full-stack application for chatting with open-source AI models
"""

import os
import json
import sqlite3
from datetime import datetime
from typing import Optional, List
from contextlib import asynccontextmanager
import threading

from fastapi import FastAPI, HTTPException, WebSocket, WebSocketDisconnect
from fastapi.responses import StreamingResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import requests

# Try to import transformers for local LLM
try:
    from transformers import AutoTokenizer, AutoModelForCausalLM
    import torch
    HAS_LOCAL_LLM = True
except ImportError:
    HAS_LOCAL_LLM = False

# ==================== Database Setup ====================

DB_PATH = "chat_data.db"

def init_db():
    """Initialize SQLite database with required tables"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Create conversations table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS conversations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL DEFAULT 'New Conversation',
            description TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Create messages table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            conversation_id INTEGER NOT NULL,
            role TEXT NOT NULL CHECK(role IN ('user', 'assistant', 'system')),
            content TEXT NOT NULL,
            tokens INTEGER,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (conversation_id) REFERENCES conversations(id) ON DELETE CASCADE
        )
    """)
    
    # Create model settings table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS model_settings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            model_name TEXT DEFAULT 'local',
            temperature REAL DEFAULT 0.7,
            max_tokens INTEGER DEFAULT 512,
            system_prompt TEXT DEFAULT 'You are a helpful AI assistant.',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Insert default settings if not exists
    cursor.execute("SELECT COUNT(*) FROM model_settings")
    if cursor.fetchone()[0] == 0:
        cursor.execute("""
            INSERT INTO model_settings (model_name, temperature, max_tokens, system_prompt)
            VALUES ('local', 0.7, 512, 'You are a helpful AI assistant.')
        """)
    
    conn.commit()
    conn.close()

# ==================== Pydantic Models ====================

class Message(BaseModel):
    id: Optional[int] = None
    conversation_id: int
    role: str  # 'user', 'assistant', 'system'
    content: str
    tokens: Optional[int] = None
    created_at: Optional[str] = None

class Conversation(BaseModel):
    id: Optional[int] = None
    title: str
    description: Optional[str] = None
    created_at: Optional[str] = None
    updated_at: Optional[str] = None

class ModelSettings(BaseModel):
    model_name: str = "local"
    temperature: float = 0.7
    max_tokens: int = 512
    system_prompt: str = "You are a helpful AI assistant."

class ChatRequest(BaseModel):
    conversation_id: int
    message: str

# ==================== Local LLM Setup ====================

class LocalLLM:
    """Local LLM inference using transformers"""
    
    def __init__(self):
        self.model = None
        self.tokenizer = None
        self.device = "cpu"
        self.model_name = "distilgpt2"  # Small, fast model
        self.is_loading = False
        self.is_ready = False
        
    def load_model(self):
        """Load the model in a separate thread"""
        if self.is_loading or self.is_ready:
            return
        
        self.is_loading = True
        
        def _load():
            try:
                print(f"Loading model: {self.model_name}...")
                self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
                self.model = AutoModelForCausalLM.from_pretrained(self.model_name)
                self.model.to(self.device)
                self.model.eval()
                self.is_ready = True
                print("✓ Model loaded successfully!")
            except Exception as e:
                print(f"Error loading model: {e}")
                self.is_loading = False
        
        thread = threading.Thread(target=_load, daemon=True)
        thread.start()
    
    def generate(self, prompt: str, temperature: float = 0.7, max_tokens: int = 512):
        """Generate text using the local model"""
        if not self.is_ready:
            return "Model is still loading. Please wait..."
        
        try:
            inputs = self.tokenizer.encode(prompt, return_tensors="pt").to(self.device)
            
            with torch.no_grad():
                outputs = self.model.generate(
                    inputs,
                    max_length=max_tokens,
                    temperature=temperature,
                    top_p=0.95,
                    do_sample=True,
                    pad_token_id=self.tokenizer.eos_token_id
                )
            
            response = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
            # Remove the input prompt from the response
            response = response[len(prompt):].strip()
            return response
        except Exception as e:
            return f"Error generating response: {str(e)}"

# Initialize local LLM
local_llm = LocalLLM() if HAS_LOCAL_LLM else None

# ==================== Database Helper Functions ====================

def get_db_connection():
    """Get a database connection"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def create_conversation(title: str = "New Conversation", description: str = None) -> int:
    """Create a new conversation and return its ID"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO conversations (title, description) VALUES (?, ?)",
        (title, description)
    )
    conn.commit()
    conversation_id = cursor.lastrowid
    conn.close()
    return conversation_id

def get_conversations() -> List[dict]:
    """Get all conversations"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM conversations ORDER BY updated_at DESC")
    conversations = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return conversations

def get_conversation(conversation_id: int) -> dict:
    """Get a specific conversation"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM conversations WHERE id = ?", (conversation_id,))
    conversation = dict(cursor.fetchone() or {})
    conn.close()
    return conversation

def update_conversation(conversation_id: int, title: str = None, description: str = None):
    """Update a conversation"""
    conn = get_db_connection()
    cursor = conn.cursor()
    if title:
        cursor.execute(
            "UPDATE conversations SET title = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ?",
            (title, conversation_id)
        )
    if description is not None:
        cursor.execute(
            "UPDATE conversations SET description = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ?",
            (description, conversation_id)
        )
    conn.commit()
    conn.close()

def delete_conversation(conversation_id: int):
    """Delete a conversation and all its messages"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM conversations WHERE id = ?", (conversation_id,))
    conn.commit()
    conn.close()

def add_message(conversation_id: int, role: str, content: str, tokens: int = None) -> int:
    """Add a message to a conversation"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO messages (conversation_id, role, content, tokens) VALUES (?, ?, ?, ?)",
        (conversation_id, role, content, tokens)
    )
    conn.commit()
    message_id = cursor.lastrowid
    # Update conversation's updated_at
    cursor.execute(
        "UPDATE conversations SET updated_at = CURRENT_TIMESTAMP WHERE id = ?",
        (conversation_id,)
    )
    conn.commit()
    conn.close()
    return message_id

def get_messages(conversation_id: int) -> List[dict]:
    """Get all messages in a conversation"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM messages WHERE conversation_id = ? ORDER BY created_at ASC",
        (conversation_id,)
    )
    messages = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return messages

def get_model_settings() -> dict:
    """Get current model settings"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM model_settings LIMIT 1")
    settings = dict(cursor.fetchone() or {})
    conn.close()
    return settings

def update_model_settings(model_name: str = None, temperature: float = None, 
                         max_tokens: int = None, system_prompt: str = None):
    """Update model settings"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    updates = []
    params = []
    
    if model_name is not None:
        updates.append("model_name = ?")
        params.append(model_name)
    if temperature is not None:
        updates.append("temperature = ?")
        params.append(temperature)
    if max_tokens is not None:
        updates.append("max_tokens = ?")
        params.append(max_tokens)
    if system_prompt is not None:
        updates.append("system_prompt = ?")
        params.append(system_prompt)
    
    if updates:
        updates.append("updated_at = CURRENT_TIMESTAMP")
        query = f"UPDATE model_settings SET {', '.join(updates)}"
        cursor.execute(query, params)
        conn.commit()
    
    conn.close()

# ==================== FastAPI App Setup ====================

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan context manager for startup and shutdown"""
    # Startup
    init_db()
    print("✓ Database initialized")
    
    if HAS_LOCAL_LLM and local_llm:
        print("✓ Loading local LLM model...")
        local_llm.load_model()
    else:
        print("⚠ Local LLM not available. Install: pip install transformers torch")
    
    yield
    # Shutdown
    print("✓ Application shutting down")

app = FastAPI(
    title="Local AI Chat Platform",
    description="A full-stack application for chatting with open-source AI models",
    version="1.0.0",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==================== API Routes ====================

@app.get("/api/health")
async def health_check():
    """Check API health and model status"""
    model_ready = False
    model_status = "Not loaded"
    
    if HAS_LOCAL_LLM and local_llm:
        if local_llm.is_ready:
            model_ready = True
            model_status = "Ready"
        elif local_llm.is_loading:
            model_status = "Loading..."
        else:
            model_status = "Not started"
    
    return {
        "status": "ok",
        "model_ready": model_ready,
        "model_status": model_status,
        "model_type": "local" if HAS_LOCAL_LLM else "none"
    }

# ==================== Conversation Routes ====================

@app.post("/api/conversations")
async def create_new_conversation(title: str = "New Conversation", description: str = None):
    """Create a new conversation"""
    conversation_id = create_conversation(title, description)
    return {
        "id": conversation_id,
        "title": title,
        "description": description,
        "created_at": datetime.now().isoformat()
    }

@app.get("/api/conversations")
async def list_conversations():
    """Get all conversations"""
    return get_conversations()

@app.get("/api/conversations/{conversation_id}")
async def get_conversation_detail(conversation_id: int):
    """Get a specific conversation with all messages"""
    conversation = get_conversation(conversation_id)
    if not conversation:
        raise HTTPException(status_code=404, detail="Conversation not found")
    
    messages = get_messages(conversation_id)
    return {
        "conversation": conversation,
        "messages": messages
    }

@app.put("/api/conversations/{conversation_id}")
async def update_conversation_detail(conversation_id: int, title: str = None, description: str = None):
    """Update a conversation"""
    conversation = get_conversation(conversation_id)
    if not conversation:
        raise HTTPException(status_code=404, detail="Conversation not found")
    
    update_conversation(conversation_id, title, description)
    return {"status": "updated"}

@app.delete("/api/conversations/{conversation_id}")
async def delete_conversation_detail(conversation_id: int):
    """Delete a conversation"""
    conversation = get_conversation(conversation_id)
    if not conversation:
        raise HTTPException(status_code=404, detail="Conversation not found")
    
    delete_conversation(conversation_id)
    return {"status": "deleted"}

# ==================== Message Routes ====================

@app.post("/api/conversations/{conversation_id}/messages")
async def send_message(conversation_id: int, request: ChatRequest):
    """Send a message and get a streaming response"""
    conversation = get_conversation(conversation_id)
    if not conversation:
        raise HTTPException(status_code=404, detail="Conversation not found")
    
    # Check if model is ready
    if not (HAS_LOCAL_LLM and local_llm and local_llm.is_ready):
        raise HTTPException(status_code=503, detail="Model is not ready yet. Please wait...")
    
    # Add user message to database
    add_message(conversation_id, "user", request.message)
    
    # Get model settings
    settings = get_model_settings()
    temperature = settings.get("temperature", 0.7)
    max_tokens = settings.get("max_tokens", 512)
    system_prompt = settings.get("system_prompt", "You are a helpful AI assistant.")
    
    # Get conversation history
    messages = get_messages(conversation_id)
    
    # Build prompt from conversation history
    prompt = system_prompt + "\n\n"
    for msg in messages:
        if msg["role"] == "user":
            prompt += f"User: {msg['content']}\n"
        elif msg["role"] == "assistant":
            prompt += f"Assistant: {msg['content']}\n"
    
    prompt += "Assistant: "
    
    # Generate response
    def generate():
        try:
            response = local_llm.generate(prompt, temperature, max_tokens)
            
            # Save assistant response to database
            add_message(conversation_id, "assistant", response)
            
            # Stream the response
            for char in response:
                yield f"data: {json.dumps({'content': char})}\n\n"
            
            yield f"data: {json.dumps({'done': True})}\n\n"
        except Exception as e:
            yield f"data: {json.dumps({'error': str(e)})}\n\n"
    
    return StreamingResponse(generate(), media_type="text/event-stream")

@app.get("/api/conversations/{conversation_id}/messages")
async def get_conversation_messages(conversation_id: int):
    """Get all messages in a conversation"""
    conversation = get_conversation(conversation_id)
    if not conversation:
        raise HTTPException(status_code=404, detail="Conversation not found")
    
    messages = get_messages(conversation_id)
    return {"messages": messages}

# ==================== Model Settings Routes ====================

@app.get("/api/settings")
async def get_settings():
    """Get current model settings"""
    settings = get_model_settings()
    return settings

@app.put("/api/settings")
async def update_settings(settings: ModelSettings):
    """Update model settings"""
    update_model_settings(
        model_name=settings.model_name,
        temperature=settings.temperature,
        max_tokens=settings.max_tokens,
        system_prompt=settings.system_prompt
    )
    return {"status": "updated"}

# ==================== Static Files ====================

@app.get("/")
async def root():
    """Serve the main HTML file"""
    return FileResponse("static/index.html")

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
