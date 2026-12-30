"""extra import"""
import subprocess
import unittest

"""core imports"""
from tests.commons.testHelpers.testWebs import *

PASSWORD_CODE = """
from classes.applications.graphicApplication import GraphicApplication

class TestedApplication(GraphicApplication):
    def create_content(self, window):
        window.add_element(self.get_element_class("PasswordInput")(elementName="secret", inputText="Secret", inputValue="hidden text", readOnly=False))
"""

@unittest.skipIf(WEB_IS_TESTABLE == False, WEB_MISSING_TEXT)
class Test_webWindow_s(WebTests, unittest.TestCase):
    """
        security testing class of the WebWindow

            test list:
                hidden text never given to the browser
                file changed after the authorization
                launcher started by hand
    """

    def test_security_hidden_text(self):
        self.create_web_application_folder("weather", PASSWORD_CODE)
        visitor = self.create_visitor(self.create_server())
        visitor.enter()
        visitor.open_application()
        field = visitor.receive("layout")["fields"][0]
        assert (field["isHidden"], field["text"]) == (True, "")

    def test_security_changed_file(self):
        application = self.create_web_application_folder()
        command = WebTool.get_window_command(application.applicationDirectory)
        self.write_file(os.path.join(application.applicationDirectory, "other.py"), "")
        result = subprocess.run(command, input=b"", capture_output=True)
        assert (result.returncode, result.stdout) == (APPLICATION_REFUSED_CODE, b"")

    def test_security_launcher(self):
        command = WebTool.get_window_command(self.create_web_application_folder().applicationDirectory)
        result = subprocess.run(command[:2], input=b"", capture_output=True)
        assert result.returncode == 1
        assert b"webLauncher.py" in result.stderr
