import time
from typing import Dict, List, Optional, Any, Union
from dataclasses import dataclass
import sqlite3
import json

@dataclass
class BudgetConfig:
    daily_budget: int
    per_tx_limit: int
    cooldown_seconds: int
    allowed_services: List[str]

class BudgetGuard:
    """Enforces spending limits and cooldowns for agent sessions."""
    
    def __init__(self, config: BudgetConfig, db_path: str = "audit.db"):
        self.config = config
        self.db_path = db_path
        self._init_db()
        self.session_active = False
        
    def _init_db(self):
        """Initialize SQLite for tracking sessions."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS sessions (
                session_id TEXT PRIMARY KEY,
                daily_budget INTEGER,
                per_tx_limit INTEGER,
                cooldown_seconds INTEGER,
                allowed_services TEXT,
                created_at INTEGER,
                last_tx_time INTEGER,
                budget_used INTEGER
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS transactions (
                tx_id TEXT PRIMARY KEY,
                session_id TEXT,
                amount INTEGER,
                service TEXT,
                vendor TEXT,
                status TEXT,
                created_at INTEGER,
                FOREIGN KEY (session_id) REFERENCES sessions (session_id)
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def start_session(
        self,
        session_id: str,
        daily_budget: int = None,
        per_tx_limit: int = None,
        cooldown_seconds: int = None,
        allowed_services: List[str] = None
    ) -> bool:
        """Start a new session with budget guard."""
        config = BudgetConfig(
            daily_budget=daily_budget or self.config.daily_budget,
            per_tx_limit=per_tx_limit or self.config.per_tx_limit,
            cooldown_seconds=cooldown_seconds or self.config.cooldown_seconds,
            allowed_services=allowed_services or self.config.allowed_services
        )
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT OR REPLACE INTO sessions 
            (session_id, daily_budget, per_tx_limit, cooldown_seconds, 
             allowed_services, created_at, last_tx_time, budget_used)
            VALUES (?, ?, ?, ?, ?, ?, 0, 0)
        ''', (
            session_id,
            config.daily_budget,
            config.per_tx_limit,
            config.cooldown_seconds,
            json.dumps(config.allowed_services),
            int(time.time())
        ))
        
        conn.commit()
        conn.close()
        self.session_active = True
        return True
    
    def check_budget(
        self,
        session_id: str,
        amount: int,
        service: str
    ) -> Dict[str, Any]:
        """Check if a transaction is within budget."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT daily_budget, per_tx_limit, cooldown_seconds, 
                   allowed_services, budget_used, last_tx_time
            FROM sessions WHERE session_id = ?
        ''', (session_id,))
        
        row = cursor.fetchone()
        conn.close()
        
        if not row:
            return {"allowed": False, "reason": "Session not found"}
        
        daily_budget, per_tx_limit, cooldown_sec, allowed_services_json, budget_used, last_tx = row
        allowed_services = json.loads(allowed_services_json)
        
        # Service check
        if allowed_services and service not in allowed_services:
            return {"allowed": False, "reason": "Service not allowed"}
        
        # Per-tx limit
        if amount > per_tx_limit:
            return {"allowed": False, "reason": "Exceeds per-tx limit"}
        
        # Daily budget
        if budget_used + amount > daily_budget:
            return {"allowed": False, "reason": "Daily budget exceeded"}
        
        # Cooldown
        now = int(time.time())
        if last_tx > 0 and now - last_tx < cooldown_sec:
            return {"allowed": False, "reason": "Cooldown period not elapsed"}
        
        return {"allowed": True, "remaining": daily_budget - budget_used - amount}
    
    def record_transaction(
        self,
        session_id: str,
        amount: int,
        service: str,
        vendor: str,
        status: str = "completed"
    ):
        """Record a transaction in the audit log."""
        tx_id = f"{session_id}_{int(time.time())}"
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO transactions 
            (tx_id, session_id, amount, service, vendor, status, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (tx_id, session_id, amount, service, vendor, status, int(time.time())))
        
        cursor.execute('''
            UPDATE sessions 
            SET budget_used = budget_used + ?, last_tx_time = ?
            WHERE session_id = ?
        ''', (amount, int(time.time()), session_id))
        
        conn.commit()
        conn.close()
