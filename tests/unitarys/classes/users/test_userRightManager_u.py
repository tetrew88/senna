"""extra import"""
import os
import shutil
import tempfile
import unittest
from unittest import mock

"""core imports"""
from classes.messages.message import Message
from classes.users.admin import Admin
from classes.users.invited import Invited
from classes.users.superUser import SuperUser
from classes.users.userRightManager import *
from tests.commons.commonClassTests_u import *

class MusicRight(UserRight):
    """
        right added by a mod
    """
    def __init__(self, userRightName: str = "playMusic", userRightCategories: list = None, **values):
        UserRight.__init__(self, userRightName=userRightName, userRightCategories=userRightCategories or ["Invited"], **values)

class BrokenRight(UserRight):
    """
        right of a mod which can not be created
    """
    def __init__(self):
        raise RuntimeError("secret of the mod")

class CheckFailingRight(UserRight):
    """
        right of a mod whose check crashes
    """
    def __init__(self):
        UserRight.__init__(self, userRightName="failing")

    def is_allowed_for(self, user):
        raise RuntimeError("secret of the mod")

class Test_userRightManager_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the UserRightManager

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                core rights
                add and remove a right
                rights of the mods
                is_allowed
                check_right
                check_rights
                execute
                log
                locked manager
                str
    """

    coreClass = UserRightManager

    def setUp(self):
        self.directory = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.directory, ignore_errors=True)
        self.receivedEvents = []
        self.instance = UserRightManager.create_computer_manager(self.directory)
        self.instance.on_event = self.receivedEvents.append
        self.guest = Invited(userName="lea")

    def get_events(self):
        """
            method used for get the received events: (name of the class, name of the right, detail), then forget them
        """
        events = [(type(event).__name__, event.targetUserRightName, event.subEvent) for event in self.receivedEvents]
        self.receivedEvents.clear()

        return events

    def read_log(self):
        """
            method used for read the log of the manager
        """
        with open(self.instance.logFilePath, encoding="utf-8") as openedFile:
            return openedFile.read()

    def test_creation(self):
        assert (self.instance.managerName, os.path.basename(self.instance.logFilePath), self.instance.is_available(), self.instance.isConform) == ("rights", USER_RIGHTS_LOG_FILE_NAME, True, True)
        with self.assertRaises(TypeError):
            UserRightManager(id="bad")
        with self.assertRaises(PermissionError):
            self.instance.rightsCount = 1

    def test_core_rights(self):
        assert [right.userRightName for right in self.instance.get_rights()] == list(USER_RIGHTS)
        assert self.instance.rightsCount == len(USER_RIGHTS)
        assert (self.instance.get_right("openDoors").userRightText, self.instance.get_right("unknown"), self.instance.get_right(None)) == ("Ouvrir portes et portails", None, None)
        assert [right.userRightName for right in self.instance.get_rights() if right.userRightIsForAdmin] == USER_RIGHTS_FOR_ADMIN

    def test_add_and_remove_a_right(self):
        assert self.instance.add_right(MusicRight()) == True
        assert self.instance.is_allowed(self.guest, "playMusic") == True
        assert self.instance.add_right(MusicRight()) == self.instance.add_right(UserRight()) == self.instance.add_right("playMusic") == False
        broken = MusicRight()
        broken._userRightText = 1
        assert self.instance.add_right(broken) == False
        assert self.get_events() == [("UserRightRegistered", "playMusic", ""), ("UserRightAlreadyExists", "playMusic", ""), ("FailedRegisterUserRight", "", "no name"), ("FailedRegisterUserRight", "", "right not conform"), ("FailedRegisterUserRight", "", "right not conform")]

        assert self.instance.remove_right("playMusic") == True
        assert self.instance.remove_right("playMusic") == self.instance.remove_right("openDoors") == False
        assert self.get_events() == [("UserRightUnregistered", "playMusic", ""), ("UserRightNotFound", "", ""), ("FailedUnregisterUserRight", "openDoors", "right of the core")]

    def test_rights_of_the_mods(self):
        registry = ClassRegistry(readOnly=False)
        assert self.instance.set_class_registry(None) == UserRightManager().set_class_registry(registry) == False
        assert self.instance.set_class_registry(registry) == True
        assert self.instance.get_mods_rights() == {}

        for modClass in [MusicRight, BrokenRight, Message]:
            registry.register_class(modClass)
        assert list(self.instance.get_mods_rights()) == ["playMusic"]
        # created only one time
        assert self.instance.get_right("playMusic") is self.instance.get_right("playMusic")
        assert self.read_log().count("right of a mod not created: BrokenRight (RuntimeError)") == 1
        assert "secret of the mod" not in self.read_log()
        assert self.instance.rightsCount == len(USER_RIGHTS) + 1
        assert self.instance.remove_right("playMusic") == False
        assert self.get_events() == [("FailedUnregisterUserRight", "playMusic", "right of a mod")]
        assert registry.unregister_class("MusicRight") == True
        assert self.instance.get_right("playMusic") is None

    def test_is_allowed(self):
        assert self.instance.is_allowed(self.guest, "controlLights") == True

        for user, name in [(self.guest, "openDoors"), (self.guest, "unknown"), (self.guest, None), (None, "controlLights"), (False, "controlLights"), ("lea", "controlLights")]:
            assert self.instance.is_allowed(user, name) == False
        assert self.receivedEvents == []

    def test_check_right(self):
        assert self.instance.check_right(self.guest, "controlLights") == True
        assert self.receivedEvents == []
        assert self.instance.check_right(self.guest, "openDoors") == False
        event = self.receivedEvents[0]
        assert (type(event).__name__, event.targetUserRightName, event.refusedUserName, event.refusedUserCategory, event.eventCode) == ("UserRightRefused", "openDoors", "lea", "Invited", 403)
        assert self.instance.check_right(False, "openDoors") == self.instance.check_right(self.guest, "unknown") == False
        assert (self.receivedEvents[1].refusedUserName, type(self.receivedEvents[2]).__name__) == ("", "UserRightNotFound")

    def test_check_rights(self):
        assert self.instance.check_rights(self.guest, ["controlLights", "seeMeasures"]) == True
        assert self.instance.check_rights(self.guest, ["openDoors", "controlLights", "controlAlarm"]) == False
        # each refused right gives its event
        assert [name for className, name, subEvent in self.get_events()] == ["openDoors", "controlAlarm"]
        assert [self.instance.check_rights(Admin(userName="a"), names) for names in [[], None, "openDoors", [""]]] == [False] * 4

    def test_execute(self):
        method = mock.Mock(return_value="done")
        assert self.instance.execute(self.guest, ["openDoors"], method, 1) == False
        assert method.called == False
        assert self.instance.execute(SuperUser(userName="a"), ["openDoors"], method, 1) == "done"
        method.assert_called_once_with(1)

    def test_log(self):
        self.instance.check_right(self.guest, "openDoors")
        self.instance.check_right(False, "openDoors")
        self.instance.check_right(self.guest, "unknownRight")
        self.instance.remove_right("openDoors")
        content = self.read_log()
        assert "user right refused: openDoors, lea" in content
        assert "openDoors (right of the core)" in content
        assert "unknownRight" not in content

        self.instance.add_right(CheckFailingRight())
        assert self.instance.is_allowed(self.guest, "failing") == False
        assert "right failing refused, its check failed: RuntimeError" in self.read_log()

    def test_locked_manager(self):
        manager = UserRightManager()
        assert manager.add_right(MusicRight()) == manager.remove_right("openDoors") == False
        assert manager.is_allowed(self.guest, "controlLights") == True

    def test__str__(self):
        assert f"rightsCount: {len(USER_RIGHTS)}" in str(self.instance)
        self.instance._id = "bad"
        assert str(self.instance) == "class not conform"
