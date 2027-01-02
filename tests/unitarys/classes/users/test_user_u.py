"""extra import"""
import unittest

"""core imports"""
from classes.messages.message import Message
from classes.users.admin import Admin
from classes.users.invited import Invited
from classes.users.superUser import SuperUser
from classes.users.user import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testUsers import *

class Test_user_u(UsersTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the User

            heritage:
                UsersTests
                CommonClassTests_u

            test list:
                creation
                properties
                check methods
                has category
                change category
                password
                saved data
                update
                from dict
                str
                clone
                mod keeps its own class
                changed rights
                account saved before the rights
                pin
                account saved before the PIN codes
    """

    coreClass = User

    def setUp(self):
        UsersTests.setUp(self)
        self.instance = User(userName="tetrew", id=1, readOnly=False, tags=["tag"])
        assert self.instance.set_password(PASSWORD) == True

    def test_creation(self):
        assert (self.instance.userName, self.instance.userCategory, self.instance.userCategories, self.instance.userHasPassword, self.instance.isConform) == ("tetrew", "User", ["User"], True, True)
        assert (User().userName, User().userHasPassword, User().readOnly) == ("", False, True)

        for values in [{"userName": 1}, {"userName": "a" * 33}, {"userName": " a"}, {"userName": "a\n"}, {"userPasswordHash": "motdepasse"}, {"userPasswordHash": None}, {"userPinHash": "1234"}]:
            with self.assertRaises(TypeError):
                User(**values)

    def test_properties(self):
        for name, value, badValue in [("userName", "lea", "a\n"), ("userPasswordHash", "", "bad"), ("userPinHash", "", "bad")]:
            version = self.instance.instanceVersion
            setattr(self.instance, name, value)
            assert (getattr(self.instance, name), self.instance.instanceVersion) == (value, version + 1)

            with self.assertRaises(TypeError):
                setattr(self.instance, name, badValue)
            with self.assertRaises(PermissionError):
                setattr(User(), name, value)

        for name in ["userCategory", "userCategories", "userHasPassword", "userHasPin"]:
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, getattr(self.instance, name))

    def test_check_methods(self):
        for name in ["userName", "userPasswordHash", "userPinHash"]:
            value = getattr(self.instance, name)
            setattr(self.instance, f"_{name}", 1)
            assert getattr(self.instance, f"check_{name}_conformity")() == False
            assert (self.instance.to_dict(), self.instance.get_saved_data(), str(self.instance), self.instance.clone()) == ({}, {}, "class not conform", False)
            setattr(self.instance, f"_{name}", value)
            assert self.instance.check_attributes_conformity() == True

        # values given by the class: a class which gives a bad one is not conform
        for name in ["userCategory", "userCategories", "userHasPassword", "userHasPin"]:
            with mock.patch.object(User, name, new_callable=mock.PropertyMock, return_value=1):
                assert getattr(self.instance, f"check_{name}_conformity")() == False

        self.instance._id = "bad"
        assert self.instance.check_attributes_conformity() == False

    def test_has_category(self):
        assert (self.instance.has_category("User"), self.instance.has_category("SuperUser"), self.instance.has_category(None)) == (True, False, False)
        self.instance.isActive = False
        assert self.instance.has_category("User") == False

    def test_change_category(self):
        self.instance.isActive = False
        admin = self.instance.change_category(Admin)
        assert (type(admin), admin.userName, admin.isActive, admin.tags, admin.className, admin.check_password(PASSWORD)) == (Admin, "tetrew", False, ["tag"], "Admin", True)
        assert type(admin.change_category(Invited)) is Invited

        for badClass in [Message, "Admin", None]:
            assert self.instance.change_category(badClass) == False

    def test_password(self):
        assert self.instance.check_password(PASSWORD) == True
        assert self.instance.check_password(OTHER_PASSWORD) == False
        assert self.instance.set_password("short") == False
        assert self.instance.check_password(PASSWORD) == True
        assert (User().set_password(PASSWORD), User().check_password(PASSWORD)) == (False, False)

    def test_saved_data(self):
        data = self.instance.get_saved_data()
        rebuilt = User.__init_from_dict__(data)
        assert rebuilt.userHasPassword == False
        assert rebuilt.set_saved_data(data) == True
        assert rebuilt.check_password(PASSWORD) == True

        for badData in [None, {}, {"userPasswordHash": "bad"}]:
            assert rebuilt.set_saved_data(badData) == False
        assert User().set_saved_data(data) == False

    def test_update(self):
        assert self.instance.update({"userName": "lea", "userPasswordHash": "", "unknown": 1}) == True
        assert (self.instance.userName, self.instance.userHasPassword) == ("lea", False)
        assert self.instance.update({"description": "new"}) == True
        assert self.instance.update({"unknown": 1}) == self.instance.update(1) == User().update({"userName": "a"}) == False

    def test_from_dict(self):
        rebuilt = User(readOnly=False)
        assert rebuilt.from_dict(self.instance.to_dict()) == True
        assert (rebuilt.userName, rebuilt.userHasPassword) == ("tetrew", False)

        for badData in [1, {}, {**self.instance.to_dict(), "userName": 1}, {**self.instance.to_dict(), "id": "bad"}]:
            assert rebuilt.from_dict(badData) == False
            assert rebuilt.userName == "tetrew"
        assert User().from_dict(self.instance.to_dict()) == False

        with mock.patch.object(MainClass, "to_dict", return_value=False):
            assert self.instance.to_dict() == {}
        with mock.patch.object(MainClass, "from_dict", return_value=False):
            assert rebuilt.from_dict(self.instance.to_dict()) == False

    def test__str__(self):
        assert "userName: tetrew" in str(self.instance)
        assert "userCategory: User" in str(self.instance)

    def test_clone(self):
        assert self.instance.clone().check_password(PASSWORD) == True

    def test_mod_keeps_its_own_class(self):
        # the category of a user is its class: a mod which adds a class adds a category, and never changes the other values
        class ModClass(self.coreClass):
            pass

        for rebuilt in (ModClass.__init_from_dict__(self.instance.to_dict()), ModClass.__init_from_json__(self.instance.to_json()), ModClass.__init_from_bytes__(self.instance.to_bytes())):
            assert type(rebuilt) is ModClass
            assert rebuilt.to_dict(excludeChecksum=True) == {**self.instance.to_dict(excludeChecksum=True), "userCategory": "ModClass"}
            assert rebuilt.userCategories == ["ModClass"] + self.instance.userCategories

    def test_changed_rights(self):
        assert (self.instance.userAllowedRights, self.instance.userRefusedRights) == ([], [])

        for name in ["userAllowedRights", "userRefusedRights"]:
            setattr(self.instance, name, ["openDoors"])
            assert getattr(self.instance, name) == ["openDoors"]
            assert self.instance.update({name: ["controlLights"]}) == True
            assert getattr(self.coreClass(**{name: ["openDoors"]}), name) == ["openDoors"]

            for badValue in ["openDoors", ["a", "a"], [1], None]:
                with self.assertRaises(TypeError):
                    setattr(self.instance, name, badValue)
            with self.assertRaises(TypeError):
                self.coreClass(**{name: "openDoors"})
            with self.assertRaises(PermissionError):
                setattr(self.coreClass(), name, [])

            value = getattr(self.instance, name)
            setattr(self.instance, f"_{name}", "bad")
            assert (getattr(self.instance, f"check_{name}_conformity")(), self.instance.check_attributes_conformity()) == (False, False)
            setattr(self.instance, f"_{name}", value)

        assert self.instance.set_right("openDoors", "allowed") == True
        assert (self.instance.userAllowedRights, self.instance.userRefusedRights) == (["controlLights", "openDoors"], ["controlLights"])
        assert self.instance.set_right("controlLights", "default") == self.instance.set_right("openDoors", "refused") == True
        assert (self.instance.userAllowedRights, self.instance.userRefusedRights) == ([], ["openDoors"])
        assert self.instance.set_right("open doors", "allowed") == self.instance.set_right("openDoors", "maybe") == self.coreClass().set_right("openDoors", "allowed") == False

        # too many changed rights
        self.instance.userAllowedRights = [f"right{number}" for number in range(500)]
        assert self.instance.set_right("openDoors", "allowed") == False
        assert self.instance.userRefusedRights == ["openDoors"]

    def test_account_saved_before_the_rights(self):
        data = self.instance.get_saved_data()
        del data["userAllowedRights"], data["userRefusedRights"]
        rebuilt = self.coreClass.__init_from_dict__(data)
        assert (rebuilt.userName, rebuilt.userAllowedRights, rebuilt.userRefusedRights) == ("tetrew", [], [])

        with self.assertRaises(TypeError):
            self.coreClass.__init_from_dict__({**data, "userAllowedRights": "openDoors"})

    def test_pin(self):
        assert (self.instance.userHasPin, self.instance.check_pin("1234"), self.instance.remove_pin()) == (False, False, False)
        assert (self.instance.set_pin("12"), self.instance.set_pin("1234"), self.instance.userHasPin) == (False, True, True)
        assert (self.instance.check_pin("1234"), self.instance.check_pin("4321"), self.instance.check_password("1234")) == (True, False, False)

        for copy in [self.instance.clone(), self.instance.change_category(Admin)]:
            assert copy.check_pin("1234") == True

        assert self.instance.update({"userPinHash": ""}) == True
        assert self.instance.set_pin("1234") == self.instance.remove_pin() == True
        assert self.instance.userHasPin == False
        assert User().set_pin("1234") == False

    def test_account_saved_before_the_pins(self):
        data = self.instance.get_saved_data()
        del data["userPinHash"]
        user = User.__init_from_dict__(data)
        assert (user.set_saved_data(data), user.userHasPin, user.check_password(PASSWORD)) == (True, False, True)
        assert user.set_saved_data({**data, "userPinHash": "bad"}) == False
