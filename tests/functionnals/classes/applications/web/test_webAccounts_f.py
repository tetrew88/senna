"""extra import"""
import subprocess
import sys
import unittest

"""core imports"""
from tests.commons.testHelpers.testWebs import *

@unittest.skipIf(WEB_IS_TESTABLE == False, WEB_MISSING_TEXT)
class Test_webAccounts_f(WebTests, unittest.TestCase):
    """
        functional testing class of the accounts in a browser: WebServer, WebWindow and WebApplication with a UserIdentifier

            heritage:
                WebTests

            test list:
                launcher
                application knows its visitor
    """

    def test_scenario_launcher(self):
        port = get_free_port()
        self.usersDirectory = os.path.join(self.directory, SENNA_USER_FOLDER_NAME, "users")
        self.create_accounts()
        launcher = os.path.join(os.path.dirname(EXAMPLES_DIRECTORY), "webLauncher.py")
        environment = os.environ | {"HOME": self.directory, "USERPROFILE": self.directory, "PYTHONIOENCODING": "utf-8"}
        program = subprocess.Popen([sys.executable, launcher, "--port", str(port)], stdout=subprocess.PIPE, env=environment, encoding="utf-8")

        try:
            lines = [program.stdout.readline() for number in range(2)]
            assert lines == ["Connexion avec les comptes de senna (nom et mot de passe).\n", f"Adresse : http://127.0.0.1:{port}\n"]
            visitor = Visitor(port)
            assert visitor.enter_home(userName="lea") is not None
            visitor.close()
        finally:
            program.kill()
            program.communicate()

    def test_scenario_application_knows_its_visitor(self):
        manager = self.create_accounts()
        code = """
from classes.applications.graphicApplication import GraphicApplication
from classes.users.userIdentifiers.userManager import UserManager

class TestedApplication(GraphicApplication):
    def create_user_identifier(self):
        return UserManager.create_computer_manager(USERS)

    def create_content(self, window):
        session = self.get_user_session()
        self.write_log(f"visitor {session.userName} {session.userCategory}")
"""
        application = self.create_web_application_folder(code=code.replace("USERS", repr(self.usersDirectory)))
        server = self.create_server()
        server.set_user_identifier(manager)
        visitor = self.create_visitor(server)
        assert visitor.enter(userName="lea") == {"weather": "weather"}
        visitor.open_application()
        assert visitor.receive("picture") is not None, self.read_log(application)
        assert "visitor lea SuperUser" in self.read_log(application)
        visitor.close()

        # the browser comes back with its session, then logs out
        other = self.create_visitor(server)
        other.send(session=visitor.session)
        assert other.receive("applications") is not None
        other.send(logout=True)
        assert other.receive("reason") == "loggedOut"
        assert manager.check_session(visitor.session) == False
