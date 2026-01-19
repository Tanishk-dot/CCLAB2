from locust import HttpUser, task, between

class EventsUser(HttpUser):
    # Simulate realistic user wait time
    wait_time = between(1, 2)

    # Constants
    EVENTS_ENDPOINT = "/events"
    USER_PARAM = {"user": "locust_user"}

    def on_start(self):
        """
        Runs once when a simulated user starts.
        Useful for authentication or setup.
        """
        self.headers = {
            "Accept": "application/json"
        }

    @task(1)
    def view_events(self):
        """
        Task: View events list
        """
        with self.client.get(
            self.EVENTS_ENDPOINT,
            params=self.USER_PARAM,
            headers=self.headers,
            name="GET /events",
            catch_response=True
        ) as response:
            
            if response.status_code != 200:
                response.failure(
                    f"Failed with status {response.status_code}"
                )