import sqlite3

def get_db_connection():
    conn = sqlite3.connect('tasks.db')
    conn.row_factory = sqlite3.Row  # Permite acessar as colunas pelo nome
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Cria a tabela tasks se não existir
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            done BOOLEAN NOT NULL CHECK (done IN (0, 1))
        )
    ''')
    
    # Seed inicial: insere 3 tarefas apenas se a tabela estiver vazia
    cursor.execute('SELECT COUNT(*) FROM tasks')
    if cursor.fetchone()[0] == 0:
        initial_tasks = [
            ("Aprender fundamentos de SQLite", 0),
            ("Implementar rotas CRUD com FastAPI", 1),
            ("Publicar o projeto no GitHub", 0)
        ]
        cursor.executemany('INSERT INTO tasks (title, done) VALUES (?, ?)', initial_tasks)
        conn.commit()
        
    conn.close()