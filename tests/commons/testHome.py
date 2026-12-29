"""
    tools shared by the tests of the home page: the folder of the user is a temporary folder
"""

"""core imports"""
from tests.commons.testGraphicApplications import *
from classes.applications.homeApplication import *
from tests.functionnals.classes.applications.widgets.test_widgetClient_f import WIDGET_CODE

class HomeTests(GraphicApplicationTests):
    """
        mother of the tests of the home page: an application with a widget ("music") waits outside the folder of the user
    """
    def setUp(self):
        GraphicApplicationTests.setUp(self)
        self.userDirectory = os.path.join(self.directory, "home user")
        originalMethod = HomeApplication.get_user_path
        self.userPathMethod = originalMethod
        HomeApplication.get_user_path = staticmethod(lambda name: os.path.join(self.userDirectory, name))
        self.addCleanup(setattr, HomeApplication, "get_user_path", staticmethod(originalMethod))
        self.sourcePath = self.create_folder("music", WIDGET_CODE, author="tetrew", version="2.0.0", description=" ".join(["Plays the music of the house."] * 20))
        self.home = self.create_home()

    def create_home(self):
        """
            method used for create a home page which works in the program of the test, without its window
        """
        homeDirectory = HomeApplication.get_user_path(HOME_FOLDER_NAME)
        os.makedirs(os.path.join(homeDirectory, "data"), exist_ok=True)

        return HomeApplication(applicationDirectory=homeDirectory, applicationName="senna", readOnly=False)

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
