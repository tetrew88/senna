"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHelpers.testHome import *

@unittest.skipIf(QT_IS_INSTALLED == False, QT_MISSING_TEXT)
class Test_graphicInterfaceApplicationVisitor_u(HomeTests, unittest.TestCase):
    """
        testing class of the GraphicInterfaceApplication shown to a visitor in a browser

            test list:
                choices
                two browsers
                applications
                application without window
                widgets
                settings
                ask server
    """

    def setUp(self):
        HomeTests.setUp(self)
        self.webWindow = mock.Mock()
        self.home._webWindow = self.webWindow

    def install_from_screen(self):
        """
            method used for add the application "music" as the administrator does on the screen
        """
        shutil.copytree(self.sourcePath, os.path.join(self.home.get_applications_directory(), "music"))
        self.wait_state("music", "unauthorized")
        monitor = self.home._homeMonitor
        assert monitor.authorize_application("music", monitor.get_application("music").applicationChecksum) == True
        self.home.refresh()

    def test_choices(self):
        screenPath = self.home.get_data_path(HOME_CHOICES_FILE_NAME)
        self.write_file(screenPath, '{"page": "applications", "widgets": ["music"]}')
        home = self.open_home()
        # the visitor starts with the choices of the screen, then keeps its own ones
        assert (home.get_window().windowPage, home.get_choices()["widgets"]) == ("applications", ["music"])
        home.show_page("settings")
        assert JsonFileTool.read_json_file(screenPath) == {"page": "applications", "widgets": ["music"]}
        assert JsonFileTool.read_json_file(home.get_choices_path())["page"] == "settings"
        assert os.path.basename(os.path.dirname(home.get_choices_path())) == HOME_VISITORS_FOLDER_NAME

        self.write_file(home.get_choices_path(), "[1]")
        assert home.read_choices() == {}

    def test_two_browsers(self):
        other = self.create_home()
        other._webWindow = self.webWindow
        assert self.home.get_choices() == other.get_choices()
        assert self.home.set_choice("widgets", ["music"]) == other.set_choice("page", "mods") == True
        choices = JsonFileTool.read_json_file(other.get_choices_path())
        assert (choices["widgets"], choices["page"]) == (["music"], "mods")

    def test_applications(self):
        home = self.open_home()
        self.install_from_screen()
        assert home._homeMonitor._startsApplications == False
        home.show_page("applications")
        self.touch("application:music")
        assert self.webWindow.ask_server.call_args.args == ({"kind": "open", "application": "music"},)
        assert home.get_application_state("music") == "stopped"
        # nothing can be added from the network
        assert (home.get_element("addApplication"), home.get_element("applicationsDrop")) == (None, None)
        home.show_application("music")
        assert home.get_element("start").inputText == HOME_TEXTS["startOnComputer"]
        self.touch("openApplication")
        assert self.webWindow.ask_server.call_count == 2

    def test_application_without_window(self):
        home = self.open_home()
        self.install_from_screen()
        home.on_visitor_return("music", False)
        assert home.get_window().windowPage == "home"
        home.on_visitor_return("unknown", True)
        assert home.get_window().windowPage == "home"
        home.on_visitor_return("music", True)
        assert home.get_window().windowPage == "application"
        assert home.get_element("applicationFailed").bannerTitle == HOME_TEXTS["openFailed"]
        home.open_application("music")
        home.refresh()
        assert home.get_element("applicationFailed") is None

    def test_widgets(self):
        home = self.open_home()
        self.install_from_screen()
        home.show_widget("music", True)
        home.refresh()
        # the widget is the one of the application of the computer: it is started there
        home.touch_waiting_widget(home.get_element("widget:music"))
        self.wait_state("music", "running")
        assert self.webWindow.ask_server.called == False
        home.touch_waiting_widget(home.get_element("widget:music"))
        assert home.get_window().windowPage == "application"

    def test_settings(self):
        home = self.open_home()
        home.show_page("settings")
        assert (home.get_element("fullScreen"), home.get_element("quit").inputText) == (None, HOME_TEXTS["logout"])
        self.touch("quit")
        assert self.webWindow.ask_server.call_args.args == ({"kind": "logout"},)

    def test_ask_server(self):
        self.home._webWindow = None
        assert (self.home.ask_server({}), self.home.is_in_browser()) == (False, False)
