import requests
import time
from datetime import datetime
from prometheus_client import Gauge, start_http_server

websites = [
    "https://www.google.com",
    "https://github.com",
    "https://linkedin.com/in/hannah-carrasco",
    "https://this-web-site-does-not-exist-12345.com"
]

website_up = Gauge(
    "website_up",
    "Whether the website is reachable",
    ["website"]
)

website_response_time = Gauge(
    "website_response_time_seconds",
    "Website response time in seconds",
    ["website"]
)

successful_checks = 0
failed_checks = 0

start_http_server(8000)
print("Prometheus metrics available on port 8000")

while True:

    print("\n==============================")
    print(
        "Checked at:",
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )

    for website in websites:

        try:

            response = requests.get(
                website,
                timeout=5
            )

            if response.status_code == 200:

                successful_checks += 1
                website_up.labels(website=website).set(1)

                response_time = round(
                    response.elapsed.total_seconds(),
                    3
                )

                website_response_time.labels(website=website).set(response_time)

                timestamp = datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                )

                if response_time > 1:
                    print(
                        f"WARNING: {website} is responding slowly!"
                    )

                print(f"{website} is UP!")
                print(
                    "Response Time:",
                    response_time,
                    "seconds"
                )

                with open(
                    "website-health.log",
                    "a"
                ) as log:

                    log.write(
                        f"{timestamp} | {website} | UP | Response Time: {response_time}s\n"
                    )

            else:

                failed_checks += 1

                website_up.labels(website=website).set(0)

                print(
                    f"{website} returned status code {response.status_code}"
                )

        except Exception:

            failed_checks += 1

            website_up.labels(website=website).set(0)


            timestamp = datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )

            print(f"{website} is DOWN!")

            with open(
                "website-health.log",
                "a"
            ) as log:

                log.write(
                    f"{timestamp} | {website} | DOWN\n"
                )

    print(
        f"\nSuccessful Checks: {successful_checks}"
    )

    print(
        f"Failed Checks: {failed_checks}"
    )

    print("==============================")

    time.sleep(30)