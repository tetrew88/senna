"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHelpers.testHome import *

class Test_graphicInterfaceApplication_f(HomeTests, unittest.TestCase):
    """
        functional testing class of the GraphicInterfaceApplication

            test scenarios:
                1. The user drops an application, looks at its author, authorizes it, starts it, uses its widget, stops it
                2. The home page is closed, then opened again: the page, the bar and the widgets come back, the application did not stop
                3. The home page works in the loop of its window until its closing
    """

    def test_scenario_application(self):
        home = self.open_home()
        assert self.wait_for(lambda: home.get_window().get_widget().acceptDrops()) == True
        home.show_page("applications")
        home.import_dropped_folders([self.sourcePath])
        self.wait_state("music", "unauthorized")

        # the first page warns the user
        home.show_page("home")
        assert home.get_element("alert:music") is not None
        self.touch("alert:music")
        assert home.get_window().windowPage == "application"
        assert home.get_element("applicationText0").displayText == "Auteur : tetrew"
        assert home.get_element(f"applicationTextLong{HOME_LINES_COUNT - 1}").displayText.endswith("\u2026")
        self.touch("authorize")
        self.wait_state("music", "stopped")
        assert self.wait_for(lambda: home.get_element("widgetSwitch:music") is not None) == True
        self.touch("widgetSwitch:music")
        assert self.wait_for(lambda: home.get_element("widgetSwitch:music").switchIsOn) == True

        # its widget starts it
        self.touch("applicationBack")
        assert home.get_window().windowPage == "applications"
        home.show_page("home")
        home.refresh_widgets()
        assert home.get_element("widget:music").waitingText == "Lancer music"
        home.get_element("widget:music").get_element(GRAPHIC_WIDGET_NAME).on_tap((1, 1))
        assert self.wait_for(lambda: home.get_element("title") is not None, 30) == True
        self.touch("next")
        assert self.wait_for(lambda: home.get_element("title").displayText == "two") == True
        self.wait_state("music", "running")

        home.show_page("applications")
        assert home.get_element("running:music") is not None
        self.touch("application:music")
        self.touch("stop")
        self.wait_state("music", "stopped")
        assert self.wait_for(lambda: home.get_element("start") is not None) == True
        self.touch("start")
        self.wait_state("music", "running")
        assert self.wait_for(lambda: home.get_element("revoke") is not None) == True
        self.touch("revoke")
        assert self.wait_for(lambda: home.get_new_applications() == ["music"]) == True

        # the widgets page
        home.show_page("home")
        self.touch("addWidget")
        assert home.get_window().windowPage == "widgets"
        self.touch("widgetSwitch:music")
        home.refresh()
        assert (home.get_shown_widgets(), home._widgetClients) == ([], {})
        self.touch("widgetsBack")
        assert home.get_window().windowPage == "home"

    def test_scenario_opened_again(self):
        home = self.open_home()
        self.install()
        home.show_widget("music", True)
        home.open_application("music")
        self.wait_state("music", "running")
        home.get_window().receive_page("applications")
        home.get_window().receive_page(GRAPHIC_MENU_NAME)
        home.end_window()
        home.on_stop()

        self.home = self.create_home()
        home = self.open_home()
        assert (home.get_window().windowPage, home.get_window().sideBarIsVisible) == ("applications", False)
        self.wait_state("music", "running")
        home.show_page("home")
        assert self.wait_for(lambda: home.get_element("title") is not None, 30) == True

    def test_scenario_loop(self):
        self.home.repeat(lambda: self.home.get_window().close(), 0.3)
        assert self.home.run() == 0
        assert "ERROR" not in self.read_log(self.home)
