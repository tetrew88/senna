"""extra import"""
import subprocess
import sys
import unittest

"""core imports"""
from tests.commons.testHelpers.testWebs import *

@unittest.skipIf(WEB_IS_TESTABLE == False, WEB_MISSING_TEXT)
class Test_webApplication_f(WebTests, unittest.TestCase):
    """
        functional testing class of the WebApplication

            test scenarios:
                1. The user starts webLauncher.py in a terminal, and a visitor enters with the password shown
    """

    def test_scenario_launcher(self):
        port = get_free_port()
        launcher = os.path.join(os.path.dirname(EXAMPLES_DIRECTORY), "webLauncher.py")
        # the folder of the user is replaced: the real password is never touched
        environment = os.environ | {"HOME": self.directory, "USERPROFILE": self.directory, "PYTHONIOENCODING": "utf-8"}
        program = subprocess.Popen([sys.executable, launcher, "--port", str(port)], stdout=subprocess.PIPE, env=environment, encoding="utf-8")

        try:
            lines = [program.stdout.readline() for number in range(4)]
            assert lines[0].startswith("Aucun compte")
            assert lines[1].startswith("Mot de passe : ")
            assert lines[3] == f"Adresse : http://127.0.0.1:{port}\n"
            visitor = Visitor(port)
            assert visitor.enter_home(lines[1].split(" : ")[1].strip()) is not None
            visitor.close()
        finally:
            program.kill()
            program.communicate()
