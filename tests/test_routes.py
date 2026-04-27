"""
Test Suite for the Counter API Service

Run with:
    nosetests -v --with-spec --spec-color
    coverage report -m
"""
from unittest import TestCase
from service.common import status
from service.routes import app, reset_counters


class CounterTest(TestCase):
    """Test cases for the Counter REST API"""

    @classmethod
    def setUpClass(cls):
        """Runs once before all tests — enables test mode"""
        app.testing = True

    @classmethod
    def tearDownClass(cls):
        """Runs once after all tests"""
        pass

    def setUp(self):
        """Runs before each individual test — resets state"""
        reset_counters()
        self.client = app.test_client()

    def tearDown(self):
        """Runs after each individual test"""
        pass

    # ------------------------------------------------------------------

    def test_index(self):
        """Index endpoint should return 200"""
        resp = self.client.get("/")
        self.assertEqual(resp.status_code, status.HTTP_200_OK)

    def test_health(self):
        """Health endpoint should return 200"""
        resp = self.client.get("/health")
        self.assertEqual(resp.status_code, status.HTTP_200_OK)

    def test_create_counters(self):
        """Should successfully create a new counter"""
        name = "hits"
        resp = self.client.post(f"/counters/{name}")
        self.assertEqual(resp.status_code, status.HTTP_201_CREATED)
        data = resp.get_json()
        self.assertEqual(data["name"], name)
        self.assertEqual(data["counter"], 0)

    def test_create_duplicate_counter(self):
        """Should reject creating a counter that already exists"""
        name = "hits"
        resp = self.client.post(f"/counters/{name}")
        self.assertEqual(resp.status_code, status.HTTP_201_CREATED)
        data = resp.get_json()
        self.assertEqual(data["name"], name)
        self.assertEqual(data["counter"], 0)
        # Second attempt should conflict
        resp = self.client.post(f"/counters/{name}")
        self.assertEqual(resp.status_code, status.HTTP_409_CONFLICT)

    def test_list_counters(self):
        """Should return an empty list, then one after creation"""
        resp = self.client.get("/counters")
        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        data = resp.get_json()
        self.assertEqual(len(data), 0)
        # Add one and check again
        self.client.post("/counters/visits")
        resp = self.client.get("/counters")
        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        data = resp.get_json()
        self.assertEqual(len(data), 1)

    def test_read_counters(self):
        """Should return the correct counter value after creation"""
        name = "visits"
        self.client.post(f"/counters/{name}")
        resp = self.client.get(f"/counters/{name}")
        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        data = resp.get_json()
        self.assertEqual(data["name"], name)
        self.assertEqual(data["counter"], 0)

    def test_update_counters(self):
        """Should increment the counter value by 1 on PUT"""
        name = "visits"
        self.client.post(f"/counters/{name}")
        resp = self.client.get(f"/counters/{name}")
        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        data = resp.get_json()
        self.assertEqual(data["counter"], 0)
        # Increment
        resp = self.client.put(f"/counters/{name}")
        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        data = resp.get_json()
        self.assertEqual(data["name"], name)
        self.assertEqual(data["counter"], 1)

    def test_update_missing_counters(self):
        """Should return 404 when updating a non-existent counter"""
        name = "ghost"
        resp = self.client.put(f"/counters/{name}")
        self.assertEqual(resp.status_code, status.HTTP_404_NOT_FOUND)

    def test_delete_counters(self):
        """Should delete a counter and confirm it's gone"""
        name = "temp"
        # Create it
        self.client.post(f"/counters/{name}")
        # Delete once
        resp = self.client.delete(f"/counters/{name}")
        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)
        # Delete again — should still be 204
        resp = self.client.delete(f"/counters/{name}")
        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)
        # Verify it's gone
        resp = self.client.get(f"/counters/{name}")
        self.assertEqual(resp.status_code, status.HTTP_404_NOT_FOUND)
