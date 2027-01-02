"""
    tools shared by the tests of the home page: the folder of the user is a temporary folder
"""

"""extra import"""
from unittest import mock

"""core imports"""
from tests.commons.testHelpers.testGraphicApplications import *
from classes.interfaces.graphicInterfaces.graphicInterfaceApplication import *
from tests.functionnals.classes.applications.widgets.test_widgetClient_f import WIDGET_CODE

class HomeTests(GraphicApplicationTests):
    """
        mother of the tests of the home page: an application with a widget ("music") waits outside the folder of the user
    """
    def setUp(self):
        GraphicApplicationTests.setUp(self)
        self.userDirectory = os.path.join(self.directory, "home user")
        originalMethod = GraphicInterfaceApplication.get_user_path
        self.userPathMethod = originalMethod
        GraphicInterfaceApplication.get_user_path = staticmethod(lambda name: os.path.join(self.userDirectory, name))
        self.addCleanup(setattr, GraphicInterfaceApplication, "get_user_path", staticmethod(originalMethod))
        # without accounts: the tests of the login use HomeUsersTests
        identifierMethod = GraphicInterfaceApplication.create_user_identifier
        self.identifierMethod = identifierMethod
        GraphicInterfaceApplication.create_user_identifier = lambda home: None
        self.addCleanup(setattr, GraphicInterfaceApplication, "create_user_identifier", identifierMethod)
        self.sourcePath = self.create_folder("music", WIDGET_CODE, author="tetrew", version="2.0.0", description=" ".join(["Plays the music of the house."] * 20))
        self.home = self.create_home()

    def create_home(self):
        """
            method used for create a home page which works in the program of the test, without its window
        """
        homeDirectory = GraphicInterfaceApplication.get_user_path(HOME_FOLDER_NAME)
        os.makedirs(os.path.join(homeDirectory, "data"), exist_ok=True)

        return GraphicInterfaceApplication(applicationDirectory=homeDirectory, applicationName="senna", readOnly=False)

    def open_home(self):
        """
            method used for open the home page as on_start does, without waiting its end
        """
        home = self.home
        home.enable_mods()
        GraphicElement.set_class_registry(home.get_class_registry())
        GraphicElement.set_graphic_theme(home.create_theme())
        home._window = home.create_window()
        home.create_content(home.get_window())
        assert home.get_window().open() == True
        self.addCleanup(self.close_home, home)

        return home

    def close_home(self, home):
        """
            method used for end a home page and the applications that it started
        """
        for name in home.get_applications_names():
            application = home._homeMonitor.get_application(name)

            if application.get_state() == APPLICATION_RUNNING:
                application.stop(forceStop=True)

        home.end_window()
        home.on_stop()

    def touch(self, name: str):
        """
            method used for touch an element of the page shown
        """
        element = self.home.get_element(name)
        assert element is not None, name
        element.receive_gesture(TOUCH_TAP, (1, 1))

    def wait_state(self, name: str, state: str):
        """
            method used for wait until an application has a state
        """
        assert self.wait_for(lambda: self.home.get_application_state(name) == state, 30) == True, self.home.get_application_state(name)

    def install(self, isAuthorized: bool = True):
        """
            method used for add the application "music" to an opened home page
        """
        assert self.home.import_folder(self.sourcePath) == True
        self.wait_state("music", "unauthorized")

        if isAuthorized:
            monitor = self.home._homeMonitor
            assert monitor.authorize_application("music", monitor.get_application("music").applicationChecksum) == True

        self.home.refresh()


class HomeUsersTests(HomeTests):
    """
        mother of the tests of the login page: the accounts are in the temporary folder of the user
    """
    def setUp(self):
        HomeTests.setUp(self)
        GraphicInterfaceApplication.create_user_identifier = self.identifierMethod
        # the real password of the computer is never checked by the tests
        self.systemAnswer = None
        for name, method in [("get_system_user_name", lambda: "senna"), ("check_system_password", lambda password: self.systemAnswer)]:
            patch = mock.patch.object(UserTool, name, side_effect=method)
            patch.start()
            self.addCleanup(patch.stop)
        self.home = self.create_home()

    def write_in(self, **values):
        """
            method used for write in the fields of the page shown, as the user does
        """
        for name, value in values.items():
            assert self.home.get_element(name) is not None, name
            self.home.get_element(name).receive_text(value)

    def wait_page(self, page: str):
        """
            method used for wait until a page is shown
        """
        assert self.wait_for(lambda: self.home.get_window().windowPage == page, 10) == True, self.home.get_window().windowPage

    def wait_message(self, page: str, title: str):
        """
            method used for wait until a page of the accounts shows a message
        """
        def is_shown():
            element = self.home.get_element(f"{page}Message")

            return element is not None and element.bannerTitle == HOME_TEXTS[title] and self.home._accountWorkInProgress == False

        assert self.wait_for(is_shown, 10) == True, self.home._accountMessage

    def touch_choose_first(self):
        """
            method used for choose a password for senna, in place of the one of the computer
        """
        if self.home.get_element("firstName") is None:
            self.touch("chooseFirst")
            assert self.wait_for(lambda: self.home.get_element("firstName") is not None) == True

    def create_admin(self):
        """
            method used for create the first account on the login page
        """
        self.touch_choose_first()
        self.write_in(firstName="tetrew", firstPassword="motdepasse1", firstPasswordAgain="motdepasse1")
        self.touch("createFirst")
        self.wait_page("home")
        assert self.wait_for(lambda: self.home._accountWorkInProgress == False) == True

    def login(self, name: str, password: str):
        """
            method used for login on the login page
        """
        self.write_in(loginName=name, loginPassword=password)
        self.touch("loginButton")

    def connect(self, category: str, isVisitor: bool = False):
        """
            method used for open the home page with a connected user of a category (return: GraphicInterfaceApplication)
        """
        manager = self.home.get_user_identifier()

        if manager.has_users() == False:
            assert manager.create_first_administrator("tetrew", "motdepasse1") == True

        assert manager.create_user("lea", "motdepasse2", category) == True
        session = manager.login("lea", "motdepasse2")

        if isVisitor:
            assert self.home.set_user_session_token(session.userSessionToken) == True

        home = self.open_home()

        if isVisitor == False:
            home.set_user_session(session, False)
            home.refresh()

        return home
