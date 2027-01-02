"""extra import"""
import unittest
from datetime import datetime
from unittest import mock

"""core imports"""
from tests.commons.commonClassTests_u import CommonClassTests_u
from tests.commons.testHelpers.testHome import *

class Test_graphicInterfaceApplication_u(HomeTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the GraphicInterfaceApplication

            heritage:
                HomeTests
                CommonClassTests_u

            test list (in addition to the inherited tests):
                class conformity
                launch
                user path
                texts
                choices
                states of an application
                icons
                pages
                messages
                refused folders
                chosen folder
                mods
                full screen and side bar
                main color
                end without start
    """

    coreClass = GraphicInterfaceApplication

    def setUp(self):
        HomeTests.setUp(self)
        self.instance = self.home

    def test_class_conformity(self):
        assert (self.home.isConform, self.home.className) == (True, "GraphicInterfaceApplication")

        with self.assertRaises(TypeError):
            GraphicInterfaceApplication(applicationName=1)

    def test_launch_home(self):
        with mock.patch.object(GraphicInterfaceApplication, "run", return_value=0) as run:
            assert GraphicInterfaceApplication.launch_home() == 0
            other = os.path.join(self.directory, "other")
            assert GraphicInterfaceApplication.launch_home(other) == 0
            assert os.path.isdir(os.path.join(other, "data")) == True

            # a home page is already opened: this program
            ApplicationTool.write_running_file(other)
            assert GraphicInterfaceApplication.launch_home(other) == APPLICATION_REFUSED_CODE
            assert run.call_count == 2

    def test_get_user_path(self):
        assert self.userPathMethod("home") == os.path.join(os.path.expanduser("~"), ".senna", "home")

    def test_texts(self):
        assert self.home.get_text("author", "tetrew") == "Auteur : tetrew"
        assert self.home.get_date_text(datetime(2026, 12, 29)) == "Mardi 29 décembre"

    def test_choices(self):
        assert self.home.get_choices() == HOME_CHOICES
        assert self.home.set_choice("widgets", ["music"]) == True
        assert self.home.set_choice("widgets", ["music"]) == True
        assert HOME_CHOICES["widgets"] == []
        assert self.create_home().get_choices()["widgets"] == ["music"]

        # a bad file never prevents the start
        path = self.home.get_data_path(HOME_CHOICES_FILE_NAME)

        for content in ["{", "[1]", '{"page": 1, "sideBarIsVisible": "a", "widgets": [1]}', '{"page": "application"}', '{"page": "unknown"}']:
            self.write_file(path, content)
            assert self.create_home().get_choices() == HOME_CHOICES, content

    def test_application_states(self):
        monitor = mock.Mock()
        self.home._homeMonitor = monitor
        monitor.get_unauthorized_applications.return_value = ["new"]

        for name, processState, state in [("new", "", "unauthorized"), ("new", PROCESS_RUNNING, "running"), ("a", PROCESS_WAITING, "waiting"), ("a", PROCESS_ABANDONED, "crashed"), ("a", PROCESS_STOPPED, "stopped"), ("a", "", "stopped")]:
            monitor.get_process_state.return_value = processState
            assert self.home.get_application_state(name) == state
            assert state in HOME_TEXTS

        # in progress, but not watched
        monitor.get_application.return_value = self.home
        monitor.get_process_state.return_value = ""

        with mock.patch.object(ApplicationTool, "find_application_process", return_value=5):
            assert self.home.get_application_state("a") == "running"

        monitor.get_application.return_value = None
        assert self.home.get_application_state("a") == ""

    def test_icons(self):
        self.open_home()
        self.install()
        self.home.show_page("applications")
        assert (self.home.get_element("application:music").buttonIcon, self.home.get_element("application:music").buttonPicturePath) == ("M", "")

        # the picture of the application
        path = os.path.join(GraphicInterfaceApplication.get_user_path("applications"), "music", HOME_ICON_FILE_NAME)
        self.write_file(path, "picture")
        assert self.home.create_application_icon("music").buttonPicturePath == path

        # a long touch shows the informations
        self.home.get_element("application:music").receive_gesture(TOUCH_LONG_PRESS, (1, 1))
        assert self.home.get_window().windowPage == "application"

    def test_pages(self):
        self.open_home()

        for name in HOME_PAGES:
            if name not in ["application", "notification", "login", *HOME_ACCOUNT_PAGES]:
                self.home.show_page(name)
                assert self.home.get_window().get_page(name)["elements"] != []

        # nothing changed: the page is not created again
        element = self.home.get_element("quit")
        self.home.show_page("settings")
        element = self.home.get_element("fullScreen")
        self.home.refresh()
        assert self.home.get_element("fullScreen") is element

        # without accounts, their pages are never shown
        for name in ["login", *HOME_ACCOUNT_PAGES]:
            self.home.show_page(name)
            assert self.home.get_window().windowPage in ["settings", "home"]

        # an application which does not exist anymore
        self.home.show_application("unknown")
        assert self.home.get_window().windowPage == "applications"

    def test_message(self):
        self.open_home()
        self.home.show_page("applications")
        self.home.show_message("copied", "copiedText", "music", "good")
        self.home.refresh()
        assert self.home.get_element("applicationsDrop").bannerTitle == "Ajouté : music"
        self.home.show_page("settings")
        assert self.home.get_element("settingsMessage") is None
        self.home.show_message("copied", "copiedText", "music", "good")
        self.home.refresh()
        assert self.home.get_element("settingsMessage") is not None
        self.home._messageTime -= HOME_MESSAGE_DURATION + 1
        self.home.refresh()
        assert self.home.get_element("settingsMessage") is None

    def test_refused_folders(self):
        self.open_home()
        assert self.home.import_folder(self.directory) == False
        assert self.home._message["bannerTitle"].startswith("Impossible")
        assert self.home.import_folders([self.sourcePath, self.sourcePath]) == False
        assert self.home._message["bannerTitle"] == "Déjà installé : music"
        shutil.rmtree(os.path.join(GraphicInterfaceApplication.get_user_path("applications"), "music"))

        with mock.patch.object(FolderTool, "copy_folder", return_value=False):
            assert self.home.import_folder(self.sourcePath) == False
            assert self.home._message["displayText"] == HOME_TEXTS["failedCopy"]

    def test_choose_folder(self):
        self.open_home()

        with mock.patch.object(QtTool, "choose_folder", return_value=""):
            self.home.choose_folder()
            assert self.home.get_applications_names() == []

        with mock.patch.object(QtTool, "choose_folder", return_value=self.sourcePath):
            self.home.show_page("applications")
            self.touch("addApplication")
            assert self.wait_for(lambda: self.home.get_applications_names() == ["music"]) == True

    def test_mods(self):
        self.open_home()
        assert self.home.import_folder(os.path.join(EXAMPLES_DIRECTORY, "mods", "spaceship")) == True
        self.home.show_page("mods")
        assert self.home.get_element("modSwitch:spaceship").switchIsOn == False
        self.touch("modSwitch:spaceship")
        self.home.refresh()
        assert self.home.get_mod_manager().get_unauthorized_mods() == []
        assert self.home.get_element("modSwitch:spaceship").switchIsOn == True
        self.touch("modSwitch:spaceship")
        assert self.home.get_mod_manager().get_unauthorized_mods() == ["spaceship"]

    def test_full_screen_and_side_bar(self):
        self.open_home()
        self.home.show_page("settings")
        self.touch("fullScreen")
        assert self.home.get_window().get_widget().isFullScreen() == True
        self.touch("barVisible")
        assert self.home.get_window().sideBarIsVisible == False
        choices = self.create_home().get_choices()
        assert (choices["windowIsFullScreen"], choices["sideBarIsVisible"]) == (True, False)

        # the same switch leaves the full screen
        self.home.refresh()
        self.touch("fullScreen")
        assert self.home.get_window().get_widget().isFullScreen() == False
        assert self.create_home().get_choices()["windowIsFullScreen"] == False

    def test_accent_color(self):
        self.open_home()
        self.home.show_page("settings")
        self.touch(HOME_COLORS[1])
        self.home.refresh()
        assert GraphicElement.get_graphic_theme().get_color("accent") == HOME_COLORS[1]
        assert self.home.get_element(HOME_COLORS[1]).buttonIcon == "\u2714"

        # the other values of the user stay
        self.write_file(self.themePath, '{"themeName": "mine", "themeColors": {"card": "#111111"}}')
        assert self.home.set_accent_color(HOME_COLORS[2]) == True
        assert json.loads(open(self.themePath, encoding="utf-8").read()) == {"themeName": "mine", "themeColors": {"card": "#111111", "accent": HOME_COLORS[2]}}

        # a file which can not be read is never replaced
        for content in ["{", '{"themeColors": 1}']:
            self.write_file(self.themePath, content)
            assert self.home.set_accent_color(HOME_COLORS[0]) == False
            assert open(self.themePath, encoding="utf-8").read() == content

    def test_quit(self):
        self.open_home()
        self.home.show_page("settings")
        self.touch("quit")
        assert self.wait_for(self.home.is_stop_asked) == True
        # the end of Qt is executed now: it must not close the window of the next test
        QtTool.refresh_application()

    def test_end_without_start(self):
        assert self.home.on_stop() is None

    def test_notifications(self):
        home = self.open_home()
        manager = home.get_notification_manager()
        bar = home.get_window()._sideBar
        home.show_page("notifications")
        assert [home.get_element(name) is not None for name in ("noNotification", "readNotifications", "eraseNotifications")] == [True, False, False]

        # the three newest ones are on the first page
        for index, level in enumerate(["information", "good", "warning", "error", "error"]):
            assert manager.notify(f"message {index}", f"first line\nsecond {index}", level, "house") == True
        assert manager.notify("message 4", "first line\nsecond 4", "error", "house") == True
        home.show_page("home")
        notifications = manager.get_notifications()
        assert [home.get_element(f"notification:{notification.uuid}") is not None for notification in notifications] == [True, True, True, False, False]
        banner = home.get_element(f"notification:{notifications[0].uuid}")
        assert (banner.bannerTitle, banner.alertLevel, banner.displayText.endswith(" - first line")) == ("message 4 (2 fois)", "error", True)
        assert bar.get_elements()["notifications"].inputText == "5"

        # all of them are on their page
        self.touch("moreNotifications")
        assert home.get_window().windowPage == "notifications"
        assert all(home.get_element(f"read:{notification.uuid}") is not None for notification in notifications)

        # one touch shows the complete text: it is read
        self.touch(f"read:{notifications[0].uuid}")
        assert home.get_window().windowPage == "notification"
        assert self.wait_for(lambda: len(home.get_unread_notifications()) == 4) == True
        home.refresh()
        assert bar.get_elements()["notifications"].inputText == "4"
        texts = [element.displayText for element in home.get_element("notificationCard").get_elements().values()]
        assert [text in " ".join(texts) for text in ("second 4", "De : house", "2 fois")] == [True, True, True]

        # removed by another program: the page is closed
        assert manager.remove_notification(notifications[0].uuid) == True
        home.refresh()
        assert home.get_window().windowPage == "notifications"
        self.touch("readNotifications")
        assert self.wait_for(lambda: home.get_unread_notifications() == []) == True
        home.refresh()
        assert (bar.get_elements()["notifications"].inputText, home.get_element("readNotifications")) == ("", None)
        assert home.get_element(f"read:{notifications[1].uuid}").bannerColor == "quietText"

        self.touch(f"read:{notifications[1].uuid}")
        self.touch("eraseNotification")
        assert self.wait_for(lambda: manager.notificationsCount == 3) == True
        self.touch("notificationBack")
        self.touch("eraseNotifications")
        assert self.wait_for(lambda: manager.notificationsCount == 0) == True

        # without text and without sender
        assert manager.notify("alone") == True
        home.refresh()
        self.touch(f"read:{manager.get_notifications()[0].uuid}")
        assert home.get_window().windowPage == "notification"

    def test_notification_date(self):
        notification = Notification(notificationTitle="a")
        assert len(self.home.get_notification_date(notification)) == 5
        notification._instantiationDatetime = notification.instantiationDatetime.replace(year=2020, month=3, day=15)
        assert self.home.get_notification_date(notification)[:5] == "15/03"
