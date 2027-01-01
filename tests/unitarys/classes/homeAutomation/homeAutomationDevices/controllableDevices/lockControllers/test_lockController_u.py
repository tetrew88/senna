"""extra import"""
import unittest

"""core imports"""
from globalValues import HOME_AUTOMATION_ROLE_LOCKING
from classes.homeAutomation.homeAutomationDevices.controllableDevices.lockControllers.lockController import *
from classes.homeAutomation.homeAutomationDevices.controllableDevices.controllableDevice import ControllableDevice
from tests.commons.commonDeviceTests_u import *

class Test_lockController_u(CommonDeviceTests_u, unittest.TestCase):
    """
        testing class of the LockController

            heritage:
                CommonDeviceTests_u

            test list (in addition to the inherited tests):
                door
                state events
    """

    coreClass = LockController
    mothers = (ControllableDevice,)
    valuesKeys = ["doorLocked", "jammed"]
    role = HOME_AUTOMATION_ROLE_LOCKING

    def test_door(self):
        lock = self.coreClass(readOnly=False)
        assert (lock.is_door_locked(), lock.is_jammed()) == (False, False)
        assert lock.lock_door() == True
        # only asked: the lock did not answer yet
        assert lock.is_door_locked() == False
        lock.confirm_value("doorLocked", True)
        assert (lock.is_door_locked(), lock.readOnly) == (True, False)
        assert lock.unlock_door() == lock.confirm_value("doorLocked", False) == True
        assert lock.is_door_locked() == False
        assert lock.confirm_value("jammed", True) == lock.is_jammed() == True

        # lock and unlock only protect the class, they never move the lock
        lock.lock()
        assert (lock.readOnly, lock.lock_door(), lock.unlock_door(), lock.get_waiting_values()) == (True, False, False, [])

        lock.unlock()
        lock.remove_value("doorLocked")
        lock.remove_value("jammed")
        assert lock.lock_door() == lock.unlock_door() == lock.is_door_locked() == lock.is_jammed() == False

    def test_state_events(self):
        for key, oldContent, newContent, events in [("doorLocked", None, True, ["doorLocked"]), ("doorLocked", True, False, ["doorUnlocked"]), ("doorLocked", None, False, []), ("jammed", False, True, ["lockJammed"]), ("jammed", True, False, []), ("other", False, True, [])]:
            assert self.instance.get_state_events(key, oldContent, newContent) == events
