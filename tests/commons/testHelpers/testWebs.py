"""
    tools shared by the tests of the web classes: a real server on a free port of the computer, and visitors without browser
"""

"""extra import"""
import json
import os
import shutil
import socket
import struct
import time
from unittest import mock

"""core imports"""
from tests.commons.testHelpers.testGraphicApplications import *
from classes.applications.web.webServer import WebServer
from classes.applications.web.webWindow import WebWindow
from classes.interfaces.graphicInterfaces.graphicInterfaceApplication import *
from classes.applications.webApplication import WebApplication
from classes.tools.webTools.webTool import *
from classes.users.userIdentifiers.userManager import UserManager

if WEB_IS_INSTALLED:
    from websockets.exceptions import ConnectionClosed, InvalidStatus
    from websockets.sync.client import connect

WEB_IS_TESTABLE = WEB_IS_INSTALLED and QT_IS_INSTALLED
WEB_MISSING_TEXT = "websockets or Qt is not installed on this computer"

TESTED_PASSWORD = "a long password"

# window of the tests: the big button fills the width, the log tells what the visitor did
WEB_CODE = """
from classes.applications.graphicApplication import GraphicApplication

class TestedApplication(GraphicApplication):
    def create_content(self, window):
        print("a print of the user never disturbs the server")
        button = self.get_element_class("Button")(elementName="light", inputText="Light", readOnly=False)
        button.set_change_method(lambda name: self.write_log("touched"))
        window.add_element(button)
        field = self.get_element_class("TextInput")(elementName="city", inputText="City", readOnly=False)
        field.set_change_method(lambda text: self.write_log("written " + text))
        window.add_element(field)
"""

# application whose window can not be created
FAILING_WINDOW_CODE = """
from classes.applications.graphicApplication import GraphicApplication

class TestedApplication(GraphicApplication):
    def create_content(self, window):
        raise RuntimeError("test crash")
"""

def get_free_port():
    """
        method used for find a port that nobody uses
    """
    with socket.create_server(("127.0.0.1", 0)) as listener:
        return listener.getsockname()[1]

class Visitor:
    """
        browser of the tests: it speaks to the server as the page does
    """
    def __init__(self, port: int, **options):
        self.link = connect(f"ws://127.0.0.1:{port}/link", origin=f"http://127.0.0.1:{port}", max_size=None, compression=None, **options).__enter__()

    def send(self, **values):
        self.link.send(json.dumps(values))

    def receive(self, name: str = "", timeout: float = 30):
        """
            method used for wait a text message which contains a name, or a picture with the name "picture"

                return:
                    value of the message (None if the server closed the link)
        """
        result = None
        endTime = time.monotonic() + timeout

        try:
            while result is None and time.monotonic() < endTime:
                message = self.link.recv(timeout=timeout)

                if isinstance(message, bytes):
                    self.send(kind="seen")

                    if name == "picture":
                        result = message
                elif name in json.loads(message):
                    result = json.loads(message)[name]
        except (ConnectionClosed, TimeoutError):
            result = None

        return result

    def enter(self, password: str = TESTED_PASSWORD, userName: str = ""):
        """
            method used for give the password

                return:
                    dict ({name: title} of the applications)
        """
        self.send(password=password, userName=userName)
        self.session = self.receive("session")

        return {one["name"]: one["title"] for one in self.receive("applications")}

    def enter_home(self, password: str = TESTED_PASSWORD, userName: str = "", width: int = 1280, height: int = 760):
        """
            method used for give the password to a server which shows the home page

                return:
                    bytes (first picture of the home page, None if the visitor is refused)
        """
        self.send(password=password, userName=userName)
        self.session = self.receive("session")
        self.receive("home")
        self.send(width=width, height=height, pixelRatio=1)

        return self.receive("picture")

    def tap(self, x: int, y: int):
        for gesture in (TOUCH_PRESS, TOUCH_RELEASE):
            self.send(kind="touch", gesture=gesture, x=x, y=y)

    def open_application(self, name: str = "weather", width: int = 400, height: int = 600):
        self.send(application=name, width=width, height=height, pixelRatio=1)

    def close(self):
        self.link.close()

class WebTests(GraphicApplicationTests):
    """
        mother of the tests of the web classes: the instance is a server with one authorized application, "weather"
    """
    def setUp(self):
        GraphicApplicationTests.setUp(self)
        self.folders = []
        # the accounts of the user are never touched: the ones of the tests are in the temporary folder
        self.usersDirectory = os.path.join(self.directory, "users")
        patch = mock.patch.object(WebApplication, "create_user_identifier", lambda application: UserManager.create_computer_manager(self.usersDirectory))
        patch.start()
        self.addCleanup(patch.stop)

    def create_web_application_folder(self, name: str = "weather", code: str = WEB_CODE, isAuthorized: bool = True):
        application = self.create_application(name, code, isAuthorized)
        self.folders.append(application.applicationDirectory)

        return application

    def create_home_server(self, page: str = "applications"):
        """
            method used for create a server which shows the home page: the folder of the user is the temporary folder, for the programs of the visitors too
            (page: page shown at the opening)
        """
        self.userDirectory = os.path.join(self.directory, SENNA_USER_FOLDER_NAME)
        self.usersDirectory = os.path.join(self.userDirectory, "users")
        self.homeDirectory = os.path.join(self.userDirectory, HOME_FOLDER_NAME)
        os.makedirs(os.path.join(self.homeDirectory, "data"), exist_ok=True)
        self.write_file(os.path.join(self.homeDirectory, "data", HOME_CHOICES_FILE_NAME), json.dumps({"page": page}))
        patch = mock.patch.dict(os.environ, {"HOME": self.directory, "USERPROFILE": self.directory})
        patch.start()
        self.addCleanup(patch.stop)
        server = self.create_server(isStarted=False)
        assert server.set_home_directory(self.homeDirectory) == True

        return server

    def install_application(self, name: str = "weather", code: str = WEB_CODE):
        """
            method used for put an authorized application in the folder of the user of create_home_server

                return:
                    str (its folder)
        """
        source = self.create_folder(name, code)
        directory = os.path.join(self.userDirectory, HOME_APPLICATIONS_FOLDER_NAME, name)
        shutil.copytree(source, directory)
        # the authorizations of the user of the programs of the visitors, not those of the tests
        path = os.path.join(self.userDirectory, APPLICATION_AUTHORIZATIONS_FILE_NAME)
        authorizations = JsonFileTool.read_json_file(path, defaultValue={})
        authorizations[ApplicationTool.get_authorization_name(directory)] = ApplicationTool.get_application_checksum(directory)
        assert JsonFileTool.write_json_file(path, authorizations) == True
        assert ApplicationTool.authorize_application(directory, ApplicationTool.get_application_checksum(directory)) == True
        self.folders.append(directory)

        return directory

    def create_server(self, serverClass=WebServer, isStarted: bool = True):
        """
            method used for create a server, stopped at the end of the test
        """
        server = serverClass(serverPort=get_free_port(), readOnly=False)
        assert server.set_password_record(WebTool.create_password_record(TESTED_PASSWORD)) == True
        assert server.set_applications_method(lambda: self.folders) == True
        self.addCleanup(server.stop)

        if isStarted:
            assert server.start() == True

        return server

    def create_accounts(self):
        """
            method used for create an administrator (tetrew), a resident (lea) and a guest (tom), with the password of the tests

                return:
                    UserManager
        """
        manager = UserManager.create_computer_manager(self.usersDirectory)
        assert manager.create_first_administrator("tetrew", TESTED_PASSWORD) == True

        for name, category in [("lea", "SuperUser"), ("tom", "Invited")]:
            assert manager.create_user(name, TESTED_PASSWORD, category) == True

        return manager

    def create_visitor(self, server, **options):
        visitor = Visitor(server.serverPort, **options)
        self.addCleanup(visitor.close)

        return visitor
