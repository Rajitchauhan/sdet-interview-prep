class BrowserSession:
    def __init__(self, browser_name: str):
        self.browser_name = browser_name
        print(f"Launching {self.browser_name}...")

    def __enter__(self):
        return self

    def open_url(self, url: str):
        print(f"Navigating to {url}")
        if "broken" in url:
            raise RuntimeError("Page crashed!")

    def close(self):
        print(f"Closing {self.browser_name}...")

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()  # पहले से बने मेथड को रीयूज़ किया
        return False  # साफ़ तौर पर बता रहे हैं कि एरर को दबाना नहीं है