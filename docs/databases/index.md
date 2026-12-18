# Databases

## SQLite via Python

Termux includes Python and the `sqlite3` module, making it easy to work with a lightweight relational database.

### Installation
```bash
pkg install python   # ensures python3 is available
# sqlite3 is included in the standard library, no extra install needed
```

### Basic Usage
```python
import sqlite3

# Connect (creates file if not exists)
conn = sqlite3.connect("example.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER
)
""")

# Insert a record
cursor.execute("INSERT INTO users (name, age) VALUES (?, ?)", ("Alice", 30))

# Commit changes
conn.commit()

# Query all records
cursor.execute("SELECT * FROM users")
rows = cursor.fetchall()
for row in rows:
    print(row)

# Close connection
conn.close()
```

### Expected Output
```
('Alice', 30)
```

### From the Terminal
```bash
python3 -c "
import sqlite3
conn = sqlite3.connect('demo.db')
c = conn.cursor()
c.execute('CREATE TABLE test (id INTEGER, value TEXT)')
c.execute('INSERT INTO test VALUES (1, \"hello\")')
conn.commit()
c.execute('SELECT * FROM test')
print(c.fetchall())
conn.close()
"
```

### Android Compatibility
Works on Termux‑AX2025 and newer. Database files are stored in the Termux home directory; use `termux-setup-storage` if you need access from the Android file system.

## MySQL / MariaDB (via Termux:API or external)

Termux does not ship a full MySQL server, but you can install the `mariadb` client and connect to a remote MariaDB server.

```bash
pkg install mariadb-client
```

### Connecting to a Remote Server
```bash
mysql -h your_host -P 3306 -u your_user -p your_database
```

### Android Compatibility
Requires network access; ensure Termux has internet permission and that firewall rules allow the connection.

## PostgreSQL (via Termux)

Similar to MariaDB, install the client:

```bash
pkg install postgresql-client
```

### Connecting
```bash
psql -h hostname -U username -d database_name
```

## References
- [SQLite Python documentation](https://docs.python.org/3/library/sqlite3.html)
- [Termux packages](https://termux.github.io/termux-packages/)
