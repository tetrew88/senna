"""extra import"""
import threading
import unittest

"""core imports"""
from classes.registries.classRegistry import ClassRegistry
from classes.users.admin import Admin
from classes.users.invited import Invited
from classes.users.userRightManager import *

class DoorsForEverybody(UserRight):
    """
        mod which tries to replace a right of the core
    """
    def __init__(self):
        UserRight.__init__(self, userRightName="openDoors")

    def is_allowed_for(self, user):
        return True

class UnclearRight(UserRight):
    """
        mod whose answer is not clear
    """
    def __init__(self):
        UserRight.__init__(self, userRightName="unclear")

    def is_allowed_for(self, user):
        return "no"

class Test_userRightManager_s(unittest.TestCase):
    """
        security testing class of the UserRightManager

            test list:
                mod which replaces a right of the core
                unclear answer of a mod
                false user
                unknown name never written
                failure of on_event
                many threads
    """

    def setUp(self):
        self.manager = UserRightManager(readOnly=False)
        self.registry = ClassRegistry(readOnly=False)
        assert self.manager.set_class_registry(self.registry) == True
        self.guest = Invited(userName="lea")

    def test_security_mod_replaces_a_right(self):
        assert self.registry.register_class(DoorsForEverybody) == True
        assert self.manager.is_allowed(self.guest, "openDoors") == False
        assert self.manager.add_right(DoorsForEverybody()) == False
        assert type(self.manager.get_right("openDoors")) is UserRight

    def test_security_unclear_answer(self):
        assert self.registry.register_class(UnclearRight) == True
        assert self.manager.is_allowed(self.guest, "unclear") is False

    def test_security_false_user(self):
        class FalseUser:
            userName = "thief"
            userCategory = "Admin"
            userCategories = ["Admin"]
            userAllowedRights = userRefusedRights = []

            def has_category(self, category):
                return True

        for user in [FalseUser(), {"userCategories": ["Admin"]}, "Admin", True, Admin]:
            assert self.manager.check_right(user, "manageUsers") == False

    def test_security_unknown_name_never_written(self):
        # the name can come from the network
        events = []
        self.manager.on_event = events.append
        assert self.manager.check_right(self.guest, "valeur-secrete") == False
        assert self.manager.check_right(self.guest, {"valeur-secrete": 1}) == False
        assert "valeur-secrete" not in "".join(str(event) + event.to_json() for event in events)

    def test_security_failure_of_on_event(self):
        # an error of the program never gives the right
        def fail(event):
            raise RuntimeError("error")

        self.manager.on_event = fail
        assert self.manager.check_right(self.guest, "openDoors") == False

    def test_security_many_threads(self):
        errors = []

        def work(number):
            try:
                for index in range(20):
                    name = f"right{number}x{index}"
                    assert self.manager.add_right(UserRight(userRightName=name)) == True
                    assert self.manager.is_allowed(self.guest, "controlLights") == True
                    assert self.manager.remove_right(name) == True
            except Exception as error:
                errors.append(error)

        threads = [threading.Thread(target=work, args=(number,)) for number in range(8)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(60)
        assert (errors, self.manager.rightsCount) == ([], len(USER_RIGHTS))
