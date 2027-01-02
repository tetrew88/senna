"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHelpers.testHome import *

@unittest.skipIf(QT_IS_INSTALLED == False, QT_MISSING_TEXT)
class Test_graphicInterfaceApplicationLock_u(HomeUsersTests, unittest.TestCase):
    """
        testing class of the GraphicInterfaceApplication: the locked screen

            heritage:
                HomeUsersTests

            test list:
                lock and unlock
                refused password
                delay
                activity
                expired session
                session locked at the start
                leave
                nobody connected
                without lock
                hidden browser
                texts
    """

    def setUp(self):
        HomeUsersTests.setUp(self)
        self.home.is_lock_used = lambda: True

    def unlock(self, password: str):
        """
            method used for write the password on the locked screen, then wait the answer
        """
        self.touch_password(password)
        assert self.wait_for(lambda: self.home._unlockInProgress == False, 20) == True
        QtTool.refresh_application()

    def touch_password(self, password: str):
        assert self.wait_for(lambda: self.home._lockScreen is not None) == True
        self.home._lockScreen.get_element("lockPassword").receive_text(password)
        self.home._lockScreen.ask_unlock()


    def test_lock(self):
        home = self.connect("SuperUser")
        home.show_page("applications")
        token = home._userSessionToken
        assert (home.lock_screen(), home.lock_screen(), home.is_screen_locked()) == (True, False, True)
        assert (home.get_window().get_cover() is home._lockScreen, home._lockScreen.lockUserName) == (True, "lea")
        assert self.wait_for(lambda: home.get_user_identifier().check_session(token).userSessionIsLocked) == True
        self.unlock("motdepasse2")
        assert (home.is_screen_locked(), home.get_window().get_cover(), home._userSessionToken) == (False, None, token)
        assert home.get_user_identifier().check_session(token).userSessionIsLocked == False
        assert (home.get_window().windowPage, home.is_allowed("useApplications")) == ("applications", True)

    def test_refused(self):
        home = self.connect("SuperUser")
        assert home.lock_screen() == True
        for index in range(5):
            self.unlock("motdepasse-faux")
            assert home.is_screen_locked() == True
        assert home._lockScreen.lockMessage.startswith("Trop d'erreurs")

        with mock.patch.object(UserManager, "is_available", return_value=False):
            self.unlock("motdepasse-faux")
        assert home._lockScreen.lockMessage == GRAPHIC_LOCK_TEXTS["unavailable"]

    def test_first_refusal(self):
        home = self.connect("SuperUser")
        assert home.lock_screen() == True
        self.unlock("motdepasse-faux")
        assert home._lockScreen.lockMessage == GRAPHIC_LOCK_TEXTS["refused"]

    def test_delay(self):
        home = self.connect("Admin")
        for value in [-1, True, "1", None]:
            assert home.set_lock_delay(value) == False
        assert (home.change_lock_delay(100), home.get_choices()["lockDelay"]) == (True, 100)
        home.check_lock()
        assert home.is_screen_locked() == False
        home._lastActivity -= 101
        home.change_lock_delay(0)
        home._lastActivity -= 101
        home.check_lock()
        assert home.is_screen_locked() == False
        home.set_lock_delay(100)
        home._lastActivity -= 101
        home.check_lock()
        assert home.is_screen_locked() == True

    def test_activity(self):
        home = self.connect("SuperUser")
        home._lastActivity = 0
        QTest.mouseClick(home.get_window().get_widget(), Qt.MouseButton.LeftButton)
        assert home._lastActivity > 0

    def test_expired_session(self):
        home = self.connect("SuperUser")
        oldToken = home._userSessionToken
        assert home.get_user_identifier().logout(oldToken) == True
        home.check_user_session()
        home.check_user_session()
        QtTool.refresh_application()
        assert (home.is_screen_locked(), home._lockScreen.lockMessage) == (True, GRAPHIC_LOCK_TEXTS["expired"])
        self.unlock("motdepasse2")
        assert (home.is_screen_locked(), home._userSession.userName, home._userSessionToken != oldToken) == (False, "lea", True)

    def test_locked_at_the_start(self):
        home = self.connect("SuperUser")
        session = home.get_user_identifier().login("lea", "motdepasse2")
        assert home.get_user_identifier().lock_session(session.userSessionToken) == True
        home._userSessionToken = session.userSessionToken
        home.check_user_session()
        QtTool.refresh_application()
        assert (home.is_screen_locked(), home._lockScreen.lockMessage) == (True, GRAPHIC_LOCK_TEXTS["locked"])

    def test_leave(self):
        home = self.connect("SuperUser")
        token = home._userSessionToken
        assert home.lock_screen() == True
        home.leave_lock_screen()
        assert (home.is_screen_locked(), home._userSessionToken, home.get_window().windowPage) == (False, "", "login")
        assert self.wait_for(lambda: home.get_user_identifier().check_session(token) is False) == True

    def test_nobody_connected(self):
        home = self.open_home()
        assert (home.lock_screen(), home.is_screen_locked()) == (False, False)

    def test_without_lock(self):
        self.home.is_lock_used = lambda: False
        home = self.connect("SuperUser")
        assert GraphicInterfaceApplication.is_lock_used(home) == False
        home.get_user_identifier().logout(home._userSessionToken)
        home.check_user_session()
        home.refresh()
        assert (home.is_screen_locked(), home.get_window().windowPage) == (False, "login")

    def test_hidden_browser(self):
        self.home._webWindow = mock.Mock()
        self.home._webWindow.is_hidden.return_value = True
        home = self.connect("SuperUser", True)
        home._lastActivity = 0
        home.check_lock()
        assert home.is_screen_locked() == False
        self.home._webWindow.is_hidden.return_value = False
        home._lastActivity = time.monotonic() - 301
        home.check_lock()
        assert home.is_screen_locked() == True
        # only the server gives a session to a browser
        assert home.open_new_session("lea", "motdepasse2") == False

    def test_texts(self):
        assert self.home.get_lock_text("paused", 30) == "Trop d'erreurs : attends 30 secondes"
        assert set(GRAPHIC_LOCK_TEXTS) >= {"locked", "expired", "password", "unlock", "leave"}
