"""extra import"""
import http.client
import unittest

"""core imports"""
from tests.commons.testHelpers.testWebs import *

@unittest.skipIf(WEB_IS_TESTABLE == False, WEB_MISSING_TEXT)
class Test_webServer_s(WebTests, unittest.TestCase):
    """
        security testing class of the WebServer

            test list:
                closed by default, and https needed for the house
                page and unknown addresses
                address of internet
                other web site
                bad passwords, and bad first messages
                application not authorized, or outside of the list
                too many windows
                bad messages of a visitor
                secrets never in the texts of the class
    """

    def ask(self, server, path: str, **headers):
        connection = http.client.HTTPConnection("127.0.0.1", server.serverPort, timeout=10)
        connection.request("GET", path, headers=headers)
        answer = connection.getresponse()
        content = answer.read()
        connection.close()

        return answer.status, content, answer.headers

    def test_security_closed_by_default(self):
        server = self.create_server()
        assert server._server.socket.getsockname()[0] == "127.0.0.1"
        openServer = WebServer(serverPort=get_free_port(), serverIsOpen=True, readOnly=False)
        assert openServer.start() == False
        path = os.path.join(self.directory, "certificate.pem")
        assert WebTool.create_certificate(path, WEB_LOCAL_ADDRESS) == True
        openServer.set_certificate_path(path)
        assert openServer.start() == True
        self.addCleanup(openServer.stop)

        with self.assertRaises((OSError, http.client.HTTPException)):
            self.ask(openServer, "/")

    def test_security_page(self):
        server = self.create_server()
        status, content, headers = self.ask(server, "/")
        assert (status, headers["X-Content-Type-Options"]) == (200, "nosniff")
        assert b"WebSocket" in content
        assert TESTED_PASSWORD.encode() not in content

        for path in ("/webServer.py", "/../webServer.py", "/link/", "/data/webPassword.json"):
            assert self.ask(server, path)[0] == 404, path

    def test_security_internet_address(self):
        server = self.create_server()

        with mock.patch.object(WebTool, "is_house_address", return_value=False):
            assert self.ask(server, "/")[0] == 403

            with self.assertRaises(InvalidStatus):
                Visitor(server.serverPort)

    def test_security_other_web_site(self):
        server = self.create_server()

        for origin in ("https://bad.example", None):
            with self.assertRaises(InvalidStatus):
                connect(f"ws://127.0.0.1:{server.serverPort}/link", origin=origin).__enter__()

    def test_security_passwords(self):
        server = self.create_server()

        for message in ({"password": "a bad password"}, {"password": 5}, {"other": 1}, {"password": TESTED_PASSWORD, "userName": []}):
            visitor = self.create_visitor(server)
            visitor.send(**message)
            assert visitor.receive("reason") == "badPassword", message

        visitor = self.create_visitor(server)
        visitor.send(session="unknown")
        assert visitor.receive("reason") == "sessionEnded"

        for text in ("bad", "[1]", "{}"):
            visitor = self.create_visitor(server)
            visitor.link.send(text)
            assert visitor.receive("reason") is None

        server._failures["127.0.0.1"] = (WEB_MAX_FAILURES, time.monotonic())
        visitor = self.create_visitor(server)
        visitor.send(password=TESTED_PASSWORD)
        assert visitor.receive("reason") == "tooManyFailures"

    def test_security_applications(self):
        self.create_web_application_folder("music", isAuthorized=False)
        application = self.create_web_application_folder()
        server = self.create_server()

        for name in ("music", "../weather", application.applicationDirectory, 5):
            visitor = self.create_visitor(server)
            assert visitor.enter() == {"weather": "weather"}
            visitor.open_application(name)
            assert visitor.receive("reason") == "unknownApplication", name

        # a name which can not be searched, then a file changed after the choice of the visitor
        visitor = self.create_visitor(server)
        visitor.enter()
        visitor.open_application([])
        assert visitor.receive("reason") is None
        visitor = self.create_visitor(server)
        visitor.enter()
        self.write_file(os.path.join(application.applicationDirectory, "other.py"), "")
        visitor.open_application()
        assert visitor.receive("reason") in ("unknownApplication", "windowFailed")

    def test_security_too_many_windows(self):
        self.create_web_application_folder()
        server = self.create_server()
        server._windowsCount = MAX_WEB_VISITORS
        visitor = self.create_visitor(server)
        visitor.enter()
        visitor.open_application()
        assert visitor.receive("reason") == "tooManyVisitors"
        assert server._windowsCount == MAX_WEB_VISITORS

    def test_security_bad_messages(self):
        self.create_web_application_folder()
        server = self.create_server()
        visitor = self.create_visitor(server)
        visitor.enter()
        visitor.open_application()
        assert visitor.receive("picture") is not None
        visitor.send(kind="execute", code="print()")
        # the link is closed, and the window too
        assert visitor.receive("nothing") is None
        assert self.wait_until(lambda: server._windowsCount == 0) == True

    def test_security_secrets(self):
        server = self.create_server(isStarted=False)
        session = server.create_session()
        texts = str(server) + server.to_json()
        assert session not in texts
        assert server._passwordRecord["fingerprint"] not in texts
