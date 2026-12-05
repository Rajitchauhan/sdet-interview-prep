
class BrowserSession:
    def __init__(self, browser_name):
        self.browser_name = browser_name
        print(f"Launching {self.browser_name}...")
        
    def __enter__(self):
        return self

    def open_url(self, url):
        print(f"Navigating to {url}")
        if "broken" in url:
            raise RuntimeError("Page crashed!")
    

    def __exit__(self , exc_type , exc_val , exc_th):
        print(f"Closing {self.browser_name}...")

with BrowserSession("Chrome") as session:
    session.open_url("https://example.com/broken")