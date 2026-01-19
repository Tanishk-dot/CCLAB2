from locust import HttpUser, task, between
from random import randint

class MyEventsUser(HttpUser):
    wait_time = between(1, 2)

    def on_start(self):
        """Initialize user with a unique ID for variety in testing"""
        self.user_id = f"locust_user_{randint(1, 100)}"

    @task
    def view_my_events(self):
        """Fetch user's events with response validation"""
        response = self.client.get(f"/my-events?user={self.user_id}")
        if response.status_code != 200:
            response.failure(f"Unexpected status: {response.status_code}")
