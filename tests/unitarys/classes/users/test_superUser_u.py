"""extra import"""
import unittest

"""core imports"""
from classes.users.superUser import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testUsers import *

class Test_superUser_u(UsersTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the SuperUser

            heritage:
                UsersTests
                CommonClassTests_u

            test list:
                creation
                mod keeps its own class
    """

    coreClass = SuperUser

    def setUp(self):
        UsersTests.setUp(self)
        self.instance = SuperUser(userName="tetrew", readOnly=False)

    def test_creation(self):
        assert (self.instance.userCategory, self.instance.userCategories) == ("SuperUser", ["SuperUser", "User"])
        assert (self.instance.className, self.instance.classType, self.instance.isConform) == ("SuperUser", "SuperUser", True)

        with self.assertRaises(TypeError):
            SuperUser(userName=1)

    def test_mod_keeps_its_own_class(self):
        # the category of a user is its class: a mod which adds a class adds a category, and never changes the other values
        class ModClass(self.coreClass):
            pass

        for rebuilt in (ModClass.__init_from_dict__(self.instance.to_dict()), ModClass.__init_from_json__(self.instance.to_json()), ModClass.__init_from_bytes__(self.instance.to_bytes())):
            assert type(rebuilt) is ModClass
            assert rebuilt.to_dict(excludeChecksum=True) == {**self.instance.to_dict(excludeChecksum=True), "userCategory": "ModClass"}
            assert rebuilt.userCategories == ["ModClass"] + self.instance.userCategories
