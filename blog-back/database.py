import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / 'blog.db'

SEED_POSTS = [
    {
        'title': 'Сделала задание по информатике',
        'content': 'Сегодня сдала задание 5 по информатике. Получилось, вроде всё работает!',
        'comments': [
            ('Молодец!', 'John Doe'),
            ('Удачи с проектом', 'John Doe'),
        ],
    },
    {
        'title': 'Начала готовиться к экзамену',
        'content': 'Села за конспекты и начала повторять материал перед экзаменом.',
        'comments': [
            ('Ты справишься!', 'John Doe'),
            ('Главное не волноваться', 'John Doe'),
        ],
    },
]


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    with get_connection() as conn:
        conn.executescript(
            '''
            CREATE TABLE IF NOT EXISTS posts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS comments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                post_id INTEGER NOT NULL,
                content TEXT NOT NULL,
                author TEXT NOT NULL,
                FOREIGN KEY (post_id) REFERENCES posts (id)
            );
            '''
        )

        count = conn.execute('SELECT COUNT(*) FROM posts').fetchone()[0]
        if count == 0:
            _seed(conn)


def _seed(conn: sqlite3.Connection) -> None:
    for post in SEED_POSTS:
        cursor = conn.execute(
            'INSERT INTO posts (title, content) VALUES (?, ?)',
            (post['title'], post['content']),
        )
        post_id = cursor.lastrowid
        conn.executemany(
            'INSERT INTO comments (post_id, content, author) VALUES (?, ?, ?)',
            [(post_id, content, author) for content, author in post['comments']],
        )
    conn.commit()


def get_posts() -> list[dict]:
    with get_connection() as conn:
        posts = conn.execute(
            'SELECT id, title, content FROM posts ORDER BY id'
        ).fetchall()

        result = []
        for post in posts:
            comments = conn.execute(
                '''
                SELECT id, content, author
                FROM comments
                WHERE post_id = ?
                ORDER BY id
                ''',
                (post['id'],),
            ).fetchall()
            result.append({
                'id': post['id'],
                'title': post['title'],
                'content': post['content'],
                'comments': [dict(row) for row in comments],
            })
        return result
