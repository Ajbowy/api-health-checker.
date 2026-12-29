import urllib.request
import urllib.error
import time 


def check_api(url):
    start_time = time.time()

    try:
        response = urllib.request.urlopen(url, timeout=10)
        
        end_time = time.time()
        response_time = end_time - start_time

        print("API is ONLINE")
        print("Status:", response.status)
        print("Response time:", round(response_time, 3), "seconds")

        response.close()

    except urllib.error.HTTPError as error:
        end_time = time.time()
        response_time = end_time - start_time

        print("HTTP ERROR:", error.code)
        print("Response time:", round(response_time, 3), "seconds")

    except urllib.error.URLError as error:
        print("CONNECTION ERROR:", error.reason)


def main():
    url = "https://api.github.com"

    try:
        while True: 
            print("\nChecking API...")
            check_api(url)

            print("Next check in 10 seconds...")
            time.sleep(10)

    except KeyboardInterrupt:
        print("\nMonitoring stopped by user.")

if __name__ == "__main__":
    main()                