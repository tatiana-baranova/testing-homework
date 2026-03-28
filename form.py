import requests

class Form:
    def __init__(self, login, password, email=None, url=None):
        self.login = login
        self.password = password
        self.email = email
        self.url = url

    def set_url(self, url):
        try:
            res = requests.get(url)
            if res.status_code == 200:
                self.url = url
                return True
        except requests.RequestException:
            return False