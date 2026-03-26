import sqlite3
import json
from datetime import datetime
from typing import Dict, List, Optional, Any

class AuditLogger:
    """Full-text searchable audit log for all transactions."""
    
    def __init__(self, db_path: str = "audit.db"):
        self.db_path = db_path
        self._init_db()
    
    def _init_db(self):
        """Create audit tables with FTS5 indexing."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE VIRTUAL TABLE IF NOT EXISTS audit_fts USING fts5(
                session_id,
                tx_id,
                amount,
                service,
                vendor,
                status,
                metadata,
                created_at,
                content='audit_log'
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS audit_log (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT NOT NULL,
                tx_id TEXT UNIQUE NOT NULL,
                amount INTEGER NOT NULL,
                service TEXT,
                vendor TEXT,
                status TEXT NOT NULL,
                metadata TEXT,
                created_at INTEGER NOT NULL
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def log_transaction(self, tx_data: Dict[str, Any]):
        """Log a new transaction."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        tx_id = tx_data.get('tx_id')
        session_id = tx_data.get('session_id')
        amount = tx_data.get('amount')
        service = tx_data.get('service', '')
        vendor = tx_data.get('vendor', '')
        status = tx_data.get('status', 'pending')
        metadata = json.dumps(tx_data.get('metadata', {}))
        created_at = int(datetime.now().timestamp())
        
        cursor.execute('''
            INSERT OR REPLACE INTO audit_log 
            (tx_id, session_id, amount, service, vendor, status, metadata, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (tx_id, session_id, amount, service, vendor, status, metadata, created_at))
        
        # Insert into FTS5 for search
        cursor.execute('''
            INSERT INTO audit_fts (session_id, tx_id, amount, service, vendor, status, metadata, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (session_id, tx_id, amount, service, vendor, status, metadata, created_at))
        
        conn.commit()
        conn.close()
    
    def search(
        self,
        query: str,
        session_id: Optional[str] = None,
        start_time: Optional[int] = None,
        end_time: Optional[int] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Full-text search on audit log."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        base_query = "SELECT * FROM audit_fts WHERE audit_fts MATCH ?"
        params = [query]
        
        if session_id:
            base_query += " AND id IN (SELECT id FROM audit_log WHERE session_id = ?)"
            params.append(session_id)
        
        if start_time:
            base_query += " AND created_at >= ?"
            params.append(start_time)
        
        if end_time:
            base_query += " AND created_at <= ?"
            params.append(end_time)
        
        base_query += " ORDER BY created_at DESC LIMIT ?"
        params.append(limit)
        
        cursor.execute(base_query, params)
        rows = cursor.fetchall()
        
        results = []
        for row in rows:
            results.append({
                'id': row[0],
                'session_id': row[1],
                'tx_id': row[2],
                'amount': row[3],
                'service': row[4],
                'vendor': row[5],
                'status': row[6],
                'metadata': json.loads(row[7]),
                'created_at': row[8]
            })
        
        conn.close()
        return results
    
    def get_session_txs(self, session_id: str) -> List[Dict[str, Any]]:
        """Get all transactions for a session."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM audit_log WHERE session_id = ? ORDER BY created_at DESC
        ''', (session_id,))
        
        rows = cursor.fetchall()
        results = []
        
        for row in rows:
            results.append({
                'id': row[0],
                'session_id': row[1],
                'tx_id': row[2],
                'amount': row[3],
                'service': row[4],
                'vendor': row[5],
                'status': row[6],
                'metadata': json.loads(row[7]),
                'created_at': row[8]
            })
        
        conn.close()
        return results
