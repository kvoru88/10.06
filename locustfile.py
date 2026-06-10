from locust import HttpUser
from locust import task
from locust import between


class ShopUser(HttpUser):

    wait_time = between(1, 3)

    host = "https://www.demoblaze.com"

    @task(3)
    def homepage(self):

        with self.client.get(
            "/",
            catch_response=True
        ) as response:

            if response.status_code != 200:

                response.failure(
                    f"status={response.status_code}"
                )

    @task(2)
    def category(self):

        self.client.post(
            "/bycat",
            json={
                "cat": "phone"
            }
        )

    @task(1)
    def product(self):

        self.client.post(
            "/view",
            json={
                "id": "1"
            }
        )

    @task(1)
    def cart(self):

        self.client.post(
            "/viewcart",
            json={
                "cookie": "guest",
                "flag": True
            }
        )