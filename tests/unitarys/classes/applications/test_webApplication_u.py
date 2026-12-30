"""extra import"""
import contextlib
import io
import threading
import unittest

"""core imports"""
from tests.commons.commonClassTests_u import CommonClassTests_u
from tests.commons.testHelpers.testWebs import *

@unittest.skipIf(WEB_IS_TESTABLE == False, WEB_MISSING_TEXT)
class Test_webApplication_u(WebTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the WebApplication

            heritage:
                WebTests
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                get_user_path and find_applications
                set_start_choices
                prepare_password
                prepare_certificate
                start and stop
                start refused
                launch_web
    """

    coreClass = WebApplication

    def setUp(self):
        WebTests.setUp(self)
        self.webDirectory = os.path.join(self.directory, "web")
        os.makedirs(os.path.join(self.webDirectory, APPLICATION_DATA_FOLDER_NAME))
        self.instance = WebApplication(applicationDirectory=self.webDirectory, applicationName="web", readOnly=False)
        self.instance.set_start_choices(port=get_free_port())

    def launch(self, **values):
        """
            method used for launch the application in this program

                return:
                    tuple (exit code, texts written in the terminal)
        """
        texts = io.StringIO()

        # the signals of the program of the tests are not modified
        with contextlib.redirect_stdout(texts), mock.patch.object(WebApplication, "listen_system_requests", return_value=True):
            exitCode = WebApplication.launch_web(self.webDirectory, port=get_free_port(), **values)

        return exitCode, texts.getvalue()

    def test_creation(self):
        assert (WebApplication().className, WebApplication().description) == ("WebApplication", "instance of web application")

        with self.assertRaises(TypeError):
            WebApplication(applicationName=1)

    def test_paths(self):
        with mock.patch("os.path.expanduser", return_value=self.directory):
            assert WebApplication.get_user_path("web") == os.path.join(self.directory, SENNA_USER_FOLDER_NAME, "web")

        with mock.patch.object(WebApplication, "get_user_path", return_value=self.applicationsDirectory):
            assert self.instance.find_applications() == []
            application = self.create_web_application_folder()
            assert self.instance.find_applications() == [application.applicationDirectory]

    def test_set_start_choices(self):
        assert self.instance.set_start_choices(True, 9000) == True
        server = self.instance.create_server()
        assert (server.serverIsOpen, server.serverPort) == (True, 9000)
        assert (self.instance.set_start_choices(1), self.instance.set_start_choices(True, 0), WebApplication().set_start_choices()) == (False, False, False)

    def test_prepare_password(self):
        password = self.instance.prepare_password()
        assert WebTool.check_password_conformity(password) == True
        assert self.instance.prepare_password() == ""
        assert self.instance.prepare_password(True) not in ("", password)

        with mock.patch.object(WebTool, "write_private_file", return_value=False):
            assert self.instance.prepare_password(True) == ""

    def test_prepare_certificate(self):
        path = self.instance.prepare_certificate()
        assert path == self.instance.get_data_path(WEB_CERTIFICATE_FILE_NAME)

        with mock.patch.object(WebTool, "create_certificate", return_value=False):
            # still good: not created again
            assert self.instance.prepare_certificate() == path
            os.remove(path)
            assert self.instance.prepare_certificate() == ""

    def test_start_and_stop(self):
        self.instance.set_start_choices(True, get_free_port())
        self.instance.prepare_password()
        thread = threading.Thread(target=self.instance.on_start)
        texts = io.StringIO()

        with contextlib.redirect_stdout(texts):
            thread.start()
            assert self.wait_until(lambda: "Ctrl+C" in texts.getvalue()) == True
            assert self.instance._webServer.is_started() == True
            self.instance.ask_stop()
            thread.join(10)

        assert "https://" in texts.getvalue()
        self.instance.on_stop()
        assert self.instance._webServer.is_started() == False
        assert WebApplication().on_stop() is None

    def test_start_refused(self):
        with mock.patch.object(WebTool, "is_web_installed", return_value=False):
            with self.assertRaises(RuntimeError):
                self.instance.on_start()

        with mock.patch.object(WebServer, "start", return_value=False):
            with self.assertRaises(RuntimeError):
                self.instance.on_start()

    def test_launch_web(self):
        with mock.patch.object(WebServer, "start", return_value=False):
            exitCode, texts = self.launch()
            assert exitCode == APPLICATION_FAILURE_CODE
            assert "Mot de passe" in texts and "la raison est dans" in texts

        # this program is still alive: it would be the application already started
        ApplicationTool.remove_running_file(self.webDirectory)

        # the stop is asked before the start: the application ends immediately
        with mock.patch.object(WebApplication, "wait_stop", lambda application, timeout=None: application.ask_stop()):
            exitCode, texts = self.launch()
            assert exitCode == APPLICATION_SUCCESS_CODE
            assert "Mot de passe" not in texts
            assert "Mot de passe" in self.launch(newPasswordIsAsked=True)[1]

            with mock.patch.object(WebApplication, "get_user_path", return_value=self.webDirectory):
                with contextlib.redirect_stdout(io.StringIO()), mock.patch.object(WebApplication, "listen_system_requests"):
                    assert WebApplication.launch_web(port=get_free_port()) == APPLICATION_SUCCESS_CODE

        # already started: by this program
        ApplicationTool.write_running_file(self.webDirectory)
        exitCode, texts = self.launch()
        assert exitCode == APPLICATION_REFUSED_CODE
        assert "déjà lancé" in texts
