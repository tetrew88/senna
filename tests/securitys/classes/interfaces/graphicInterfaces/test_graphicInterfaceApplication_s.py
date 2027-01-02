"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHelpers.testHome import *

class Test_graphicInterfaceApplication_s(HomeTests, unittest.TestCase):
    """
        security testing class of the GraphicInterfaceApplication

            test list:
                a dropped application is never executed before its authorization
                the files changed after the reading of the user are refused
                an old folder is never replaced
                the texts of an application are never code
                an application without widget
    """

    def test_never_executed_before_the_authorization(self):
        self.open_home()
        trap = os.path.join(self.directory, "trap")
        self.sourcePath = self.create_folder("trap", f"import os\nos.mkdir({trap!r})", startsWithSenna=True)
        assert self.home.import_folder(self.sourcePath) == True
        self.wait_state("trap", "unauthorized")
        self.home.show_page("applications")
        self.touch("application:trap")
        assert self.home.get_window().windowPage == "application"
        assert self.home._homeMonitor.start_application("trap") == False
        assert self.wait_for(lambda: os.path.exists(trap), 1) == False

    def test_changed_files(self):
        self.open_home()
        self.install(isAuthorized=False)
        self.home.show_application("music")
        self.write_file(os.path.join(GraphicInterfaceApplication.get_user_path("applications"), "music", "main.py"), "print('other')")
        self.home._homeMonitor.check_applications()
        self.touch("authorize")
        assert self.wait_for(lambda: self.home.get_application_state("music") != "unauthorized", 1) == False

    def test_old_folder(self):
        self.open_home()
        self.install()
        path = os.path.join(GraphicInterfaceApplication.get_user_path("applications"), "music", "main.py")
        content = open(path, encoding="utf-8").read()
        self.write_file(os.path.join(self.sourcePath, "main.py"), "print('other')")
        assert self.home.import_folder(self.sourcePath) == False
        assert open(path, encoding="utf-8").read() == content

    def test_texts(self):
        self.open_home()
        self.sourcePath = self.create_folder("text", "", author="<b>{0}</b>", version="{}")
        assert self.home.import_folder(self.sourcePath) == True
        self.wait_state("text", "unauthorized")
        self.home.show_application("text")
        assert self.home.get_element("applicationText0").displayText == "Auteur : <b>{0}</b>"
        assert self.home.get_element("applicationText1").displayText == "Version : {}"

    def test_application_without_widget(self):
        self.open_home()
        self.sourcePath = self.create_folder("simple", "from classes.applications.application import Application\n\nclass Simple(Application):\n    pass\n")
        assert self.home.import_folder(self.sourcePath) == True
        self.wait_state("simple", "unauthorized")
        monitor = self.home._homeMonitor
        monitor.authorize_application("simple", monitor.get_application("simple").applicationChecksum)
        self.home.show_widget("simple", True)
        monitor.start_application("simple")
        self.wait_state("simple", "running")
        self.home.show_page("home")
        self.home.refresh_widgets()
        assert self.home.get_element("widget:simple").waitingText == "simple n'a pas de widget"
