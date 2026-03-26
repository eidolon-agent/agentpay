import sqlite3
from agentpay.audit import AuditLogger

print("Testing AuditLogger...")
audit = AuditLogger('test_debug.db')

# Check tables
conn = sqlite3.connect('test_debug.db')
cursor = conn.cursor()
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = cursor.fetchall()
print(f"Tables created: {tables}")

# Try insert
try:
    audit.log_transaction({
        'session_id': 'test',
        'tx_id': 'tx_001', 
        'amount': 100,
        'service': 'test',
        'vendor': 'vendor1',
        'status': 'LOCKED',
        'metadata': '{}'
    })
    print("✅ INSERT SUCCESS!")
except Exception as e:
    print(f"❌ INSERT FAILED: {e}")

import os
os.remove('test_debug.db')
