import requests
import statistics
import time

BASE = "https://www.demoblaze.com"

REPEAT = 10

ENDPOINTS = [
    ("/", "Homepage"),
    ("/config.json", "Config JSON"),
    ("/api/config", "API Config")
]


def measure(url, n=REPEAT):

    times = []
    sizes = []
    statuses = []

    for _ in range(n):

        start = time.perf_counter()

        response = requests.get(
            url,
            timeout=15
        )

        elapsed = (
            time.perf_counter() - start
        ) * 1000

        times.append(elapsed)

        sizes.append(
            len(response.content)
        )

        statuses.append(
            response.status_code
        )

    p95_index = min(
        int(n * 0.95),
        n - 1
    )

    return {

        "min":
            round(min(times), 1),

        "max":
            round(max(times), 1),

        "mean":
            round(statistics.mean(times), 1),

        "median":
            round(statistics.median(times), 1),

        "p95":
            round(
                sorted(times)[p95_index],
                1
            ),

        "stdev":
            round(
                statistics.stdev(times),
                1
            ),

        "size_kb":
            round(
                statistics.mean(sizes) / 1024,
                1
            )
    }


def test_homepage_latency():

    stats = measure(BASE)

    print("\n=== PERF-01 ===")
    print(stats)

    assert stats["mean"] < 2000
    assert stats["p95"] < 4000


def test_all_endpoints_latency():

    print("\n=== PERF-02 ===")

    for path, name in ENDPOINTS:

        try:

            s = measure(
                BASE + path,
                5
            )

            print(
                f"{name:20s} "
                f"mean={s['mean']} "
                f"p95={s['p95']} "
                f"size={s['size_kb']}KB"
            )

        except Exception as e:

            print(
                f"{name}: ERROR {e}"
            )


def test_response_headers_analysis():

    print("\n=== PERF-03 ===")

    response = requests.get(
        BASE,
        timeout=10
    )

    headers = response.headers

    keys = [

        "Content-Type",
        "Content-Length",
        "Content-Encoding",
        "Cache-Control",
        "Connection",
        "Server"

    ]

    for key in keys:

        print(
            key,
            ":",
            headers.get(
                key,
                "(missing)"
            )
        )

    print(
        "Response size:",
        round(
            len(response.content) / 1024,
            2
        ),
        "KB"
    )

    connection = headers.get(
        "Connection",
        ""
    ).lower()

    assert (
        "keep-alive" in connection
        or connection == ""
    )