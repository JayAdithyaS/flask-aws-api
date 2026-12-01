import unittest
from app import app


class FlaskAPITestCase(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_home_endpoint(self):
        res = self.client.get("/")
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.get_json()["status"], "healthy")

    def test_get_tasks(self):
        res = self.client.get("/api/tasks")
        self.assertEqual(res.status_code, 200)
        self.assertIsInstance(res.get_json()["tasks"], list)

    def test_create_task(self):
        res = self.client.post("/api/tasks", json={"title": "Test systemd service"})
        self.assertEqual(res.status_code, 201)
        self.assertEqual(res.get_json()["title"], "Test systemd service")


if __name__ == "__main__":
    unittest.main()