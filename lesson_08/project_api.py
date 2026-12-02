import requests


class AuthApi:
    def __init__(self, base_url):
        self.base_url = base_url.rstrip("/")

    def get_all_company(self, login, password):
        url = f"{self.base_url}/auth/companies"
        payload = {"login": login, "password": password}
        headers = {"Content-Type": "application/json"}
        resp = requests.post(url, json=payload, headers=headers)
        if resp.status_code == 200:
            data = resp.json()
            return data.get("content", [])
        return []

    def get_token(self, login, password, company_id):
        url = f"{self.base_url}/auth/keys"
        payload = {"login": login, "password": password,
                   "companyId": company_id}
        resp = requests.post(url, json=payload)
        if resp.status_code == 201:
            return resp.json()["key"]
        return None


class ProjectsApi:
    def __init__(self, base_url, token):
        self.base_url = base_url.rstrip("/")
        self.headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {token}",
        }

    def create_project(self, title, users=None):
        url = f"{self.base_url}/projects"
        payload = {"title": title, "users": users or {}}
        resp = requests.post(url, headers=self.headers, json=payload)
        if resp.status_code == 201:
            return resp.json()
        return {"status_code": resp.status_code}

    def get_project(self, project_id):
        url = f"{self.base_url}/projects/{project_id}"
        resp = requests.get(url, headers=self.headers)
        if resp.status_code == 200:
            return resp.json()
        return {"status_code": resp.status_code}

    def update_project(self, project_id, data):
        url = f"{self.base_url}/projects/{project_id}"
        resp = requests.put(url, headers=self.headers, json=data)
        if resp.status_code == 200:
            return resp.json()
        return {"status_code": resp.status_code}
