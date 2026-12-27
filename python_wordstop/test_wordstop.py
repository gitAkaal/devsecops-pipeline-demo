import os
import sqlite3
import unittest

from wordstop import app, DATABASE_PATH, initialize_database


class WordStopTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        initialize_database()

    def setUp(self):
        app.config.update(TESTING=True)
        initialize_database()
        self.client = app.test_client()

    def tearDown(self):
        if os.path.exists(DATABASE_PATH):
            os.remove(DATABASE_PATH)

    def test_home_endpoint(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()['status'], 'running')

    def test_login_requires_matching_credentials(self):
        response = self.client.post(
            '/login',
            data={'username': 'admin', 'password': 'admin123'},
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()['status'], 'success')

        failed = self.client.post(
            '/login',
            data={'username': 'admin', 'password': 'wrong'},
        )
        self.assertEqual(failed.get_json()['status'], 'failed')

    def test_database_is_initialized_when_available(self):
        initialize_database()
        with sqlite3.connect(DATABASE_PATH) as conn:
            count = conn.execute('SELECT COUNT(*) FROM users').fetchone()[0]
        self.assertGreaterEqual(count, 2)


if __name__ == '__main__':
    unittest.main()