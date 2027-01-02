"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHelpers.testHome import *

@unittest.skipIf(QT_IS_INSTALLED == False, QT_MISSING_TEXT)
class Test_graphicInterfaceApplicationLock_s(HomeUsersTests, unittest.TestCase):
    """
        security testing class of the GraphicInterfaceApplication: the locked screen

            heritage:
                HomeUsersTests

            test list:
                nothing is allowed on a locked screen
                an old check of the session does not lock the user who has just come back
                an old check does not open a locked screen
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


    def test_security_nothing_allowed(self):
        home = self.connect("Admin")
        home.show_page("applications")
        assert home.lock_screen() == True
        assert [right for right in USER_RIGHTS if home.is_allowed(right)] == []
        assert (home.can_add_folders(), home.set_accent_color("#ff0000"), home.is_manager_shown()) == (False, False, False)
        # the elements under the screen are not usable
        assert home.get_window()._scrollArea.isEnabled() == home.get_window()._sideBar.get_widget().isEnabled() == False
        home.refresh()
        assert home.get_window().get_cover() is home._lockScreen

    def test_security_old_check(self):
        home = self.connect("SuperUser")
        session = home.get_user_session()
        home.lock_screen()
        # the answer of a check asked before the lock
        home.receive_checked_session(session)
        assert (home.is_screen_locked(), home.is_allowed("useApplications")) == (True, False)

        def get_old_session():
            home.hide_lock_screen()

            return False

        home.get_user_session = get_old_session
        home.check_user_session()
        assert (home.is_screen_locked(), home._userSession is not False) == (False, True)
