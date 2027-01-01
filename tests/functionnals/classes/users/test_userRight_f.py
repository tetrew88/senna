"""extra import"""
import unittest

"""core imports"""
from globalValues import USER_RIGHTS
from globalValues import USER_RIGHTS_FOR_ADMIN
from classes.users.admin import Admin
from classes.users.invited import Invited
from classes.users.superUser import SuperUser
from classes.users.user import User
from classes.users.userRight import *
from classes.users.userRightManager import UserRightManager

class Test_userRight_f(unittest.TestCase):
    """
        functional testing class of the UserRight

            test list:
                rights of the categories
                guest who controls the lights but not the garage
                change of category
                right of a mod which depends on the person
    """

    def get_allowed(self, user: User):
        """
            method used for get the names of the rights of a user
        """
        return [name for name, right in UserRightManager.create_core_rights().items() if right.is_allowed_for(user)]

    def test_scenario_rights_of_the_categories(self):
        assert self.get_allowed(User(userName="a")) == []
        assert self.get_allowed(Invited(userName="a")) == ["seeMeasures", "controlLights"]
        assert set(USER_RIGHTS) - set(self.get_allowed(SuperUser(userName="a"))) == {"manageDevices", "eraseNotifications", "changeSettings", *USER_RIGHTS_FOR_ADMIN}
        assert self.get_allowed(Admin(userName="a")) == list(USER_RIGHTS)

    def test_scenario_guest(self):
        guest = Invited(userName="lea", readOnly=False)
        assert ("controlLights" in self.get_allowed(guest), "openDoors" in self.get_allowed(guest)) == (True, False)
        assert guest.set_right("openDoors", "allowed") == guest.set_right("controlLights", "refused") == True
        assert ("controlLights" in self.get_allowed(guest), "openDoors" in self.get_allowed(guest)) == (False, True)
        assert guest.set_right("openDoors", "default") == guest.set_right("controlLights", "default") == True
        assert self.get_allowed(guest) == self.get_allowed(Invited(userName="a"))

    def test_scenario_change_of_category(self):
        # the changes made for a person stay, the other rights follow the category
        resident = Invited(userName="lea", userRefusedRights=["openDoors"], userAllowedRights=["manageDevices"]).change_category(SuperUser)
        allowed = self.get_allowed(resident)
        assert ("openDoors" in allowed, "manageDevices" in allowed, "launchScenarios" in allowed) == (False, True, True)

    def test_scenario_right_of_a_mod(self):
        class LateMusicRight(UserRight):
            def is_allowed_for(self, user):
                return UserRight.is_allowed_for(self, user) and user.userName != "tom"

        right = LateMusicRight(userRightName="lateMusic", userRightCategories=["Invited"])
        assert [right.is_allowed_for(Invited(userName=name)) for name in ["lea", "tom"]] == [True, False]
