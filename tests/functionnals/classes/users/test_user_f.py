"""extra import"""
import unittest

"""core imports"""
from classes.users.admin import Admin
from classes.users.invited import Invited
from classes.users.superUser import SuperUser
from classes.users.user import *
from tests.commons.testHelpers.testUsers import *

class Test_user_f(UsersTests, unittest.TestCase):
    """
        functional testing class of the User

            heritage:
                UsersTests

            test list:
                rights
                guest becomes resident
    """

    def test_scenario_rights(self):
        for userClass, rights in [(User, ["User"]), (Invited, ["User", "Invited"]), (SuperUser, ["User", "SuperUser"]), (Admin, ["User", "SuperUser", "Admin"])]:
            assert [name for name in ["User", "Invited", "SuperUser", "Admin"] if userClass(userName="a").has_category(name)] == rights

    def test_scenario_guest_becomes_resident(self):
        user = Invited(userName="lea", readOnly=False)
        assert user.set_password(PASSWORD) == True
        user = user.change_category(SuperUser)
        data = user.get_saved_data()
        rebuilt = SuperUser.__init_from_dict__(data)
        assert rebuilt.set_saved_data(data) == True
        assert (rebuilt == user, rebuilt.checksum == user.checksum, rebuilt.check_password(PASSWORD)) == (True, True, True)
