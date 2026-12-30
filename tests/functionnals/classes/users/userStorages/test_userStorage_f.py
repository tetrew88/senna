"""extra import"""
import unittest

"""core imports"""
from classes.users.userIdentifiers.userManager import UserManager
from classes.users.userStorages.userStorage import *
from tests.commons.testHelpers.testUsers import *

class Test_userStorage_f(UsersTests, unittest.TestCase):
    """
        functional testing class of the UserStorage

            heritage:
                UsersTests

            test list:
                database
    """

    def test_scenario_database(self):
        # a database only writes these methods again: the manager does not change
        class Database(UserStorage):
            def __init__(self):
                UserStorage.__init__(self)
                self.users, self.sessions = {}, {}
            def read_users(self):
                return [self.build_user(data) for data in self.users.values()]
            def save_user(self, user):
                self.users[UserTool.get_user_name_key(user.userName)] = user.get_saved_data()
                return True
            def remove_user(self, userName):
                return self.users.pop(UserTool.get_user_name_key(userName), None) is not None
            def read_sessions(self):
                return [UserSession.__init_from_dict__(data) for data in self.sessions.values()]
            def save_session(self, session):
                self.sessions[session.userSessionFingerprint] = session.to_dict()
                return True
            def remove_session(self, sessionFingerprint):
                return self.sessions.pop(sessionFingerprint, None) is not None

        manager = UserManager(readOnly=False)
        assert manager.open(Database()) == True
        assert manager.create_first_administrator("tetrew", PASSWORD) == True
        session = manager.login("tetrew", PASSWORD)
        assert manager.check_session(session.userSessionToken).userCategory == "Admin"
        assert manager.logout(session.userSessionToken) == True
        assert manager.check_session(session.userSessionToken) == False
