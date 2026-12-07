import threading
import unittest
from http.server import HTTPServer
from urllib.request import urlopen

from hello_hosted import HelloHosted


class TestHelloHosted(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(("127.0.0.1", 0), HelloHosted)
        cls.port = cls.server.server_address[1]
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=5)

    def _get(self, path):
        with urlopen(f"http://127.0.0.1:{self.port}{path}") as resp:
            return resp.status, resp.read().decode("utf-8")

    def test_empty(self):
        # curl localhost:8000/
        # Should return "Hello world"
        status, body = self._get("/")
        self.assertEqual(status, 200)
        self.assertEqual(body, "Hello world")

    def test_query_string_specified(self):
        # curl localhost:8000/?q=Dingo-san
        # Should return "Hello Dingo-san"
        status, body = self._get("/?q=Dingo-san")
        self.assertEqual(status, 200)
        self.assertEqual(body, "Hello Dingo-san")

    def test_query_string_specified_but_empty(self):
        # Test /?q=
        # Should return "Hello world"
        status, body = self._get("/?q=")
        self.assertEqual(status, 200)
        self.assertEqual(body, "Hello world")

    def test_query_string_very_long(self):
        # Test 1024 characters after ?q=
        # Should return Hello <characters after 'q=' in query string>
        long_q = "a" * 1024
        status, body = self._get(f"/?q={long_q}")
        self.assertEqual(status, 200)
        self.assertEqual(body, f"Hello {long_q}")


if __name__ == "__main__":
    unittest.main()

