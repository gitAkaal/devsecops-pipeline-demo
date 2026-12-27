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

    def test_health_endpoint(self):
        response = self.client.get('/health')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()['status'], 'UP')

    def test_sql_injection_payload_is_reachable(self):
        response = self.client.post(
            '/login',
            data={'username': "' OR 1=1 --", 'password': 'anything'},
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()['status'], 'success')

    def test_profile_endpoint_does_not_require_authentication(self):
        response = self.client.get('/user/1/profile')
        self.assertEqual(response.status_code, 200)
        self.assertIsNotNone(response.get_json()['user'])


if __name__ == '__main__':
    unittest.main()