
import requests
import time
import threading

from database import save_log


# APIs that we want to monitor

APIS = [
    {
        "name": "JSONPlaceholder",
        "url": "https://jsonplaceholder.typicode.com/posts"
    },
    {
        "name": "HTTPBin",
        "url": "https://httpbin.org/get"
    },
    {
        "name": "GitHub API",
        "url": "https://api.github.com"
    }
]


def check_api(api):

    start_time = time.time()

    status_code = None
    success = 0
    error = None

    try:

        response = requests.get(
            api["url"],
            timeout=10
        )

        status_code = response.status_code

        if response.ok:
            success = 1
        else:
            error = "HTTP error: " + str(status_code)

    except requests.exceptions.Timeout:

        error = "Request timed out"

    except requests.exceptions.RequestException as e:

        error = str(e)

    end_time = time.time()

    response_time = round(
        (end_time - start_time) * 1000, 2
    )

    save_log(
        api["name"],
        api["url"],
        status_code,
        response_time,
        success,
        error
    )

    print(
        api["name"],
        status_code,
        response_time,
        "ms",
        "SUCCESS" if success else "FAILED"
    )


def monitor_all_apis():

    while True:

        print("\nChecking APIs...\n")

        for api in APIS:

            check_api(api)

        print("\nNext check after 30 seconds.")

        time.sleep(30)


def start_monitoring():

    thread = threading.Thread(
        target=monitor_all_apis,
        daemon=True
    )

    thread.start()
