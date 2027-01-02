"""extra import"""
import unittest
import os

"""core imports"""
from classes.childModes.childModeManager import *
from tests.commons.testHelpers.testSharedElements import *

class Test_childModeManager_s(SharedElementsTests, unittest.TestCase):
    """
        security testing class of the ChildModeManager

            heritage:
                SharedElementsTests

            test list:
                a locked manager changes nothing
                a name can not write a false line in the log
    """

    managerClass = ChildModeManager
    def test_security_locked_manager(self):
        assert self.manager.set_child_mode("lea", {"childModeDailyTime": 60, "childModeWeekendTime": 60}) == True
        self.manager.lock()
        assert (self.manager.set_child_mode("lea", {"childModeDailyTime": 0}), self.manager.set_child_mode("tom", {"childModeDailyTime": 60, "childModeWeekendTime": 60}), self.manager.give_time("lea", 15), self.manager.remove_child_mode("lea")) == (False, False, False, False)
        assert [childMode.childModeDailyTime for childMode in self.manager.get_child_modes()] == [60]

    def test_security_false_line(self):
        self.manager.set_child_mode("lea\n2027-01-02 INFO false", {"childModeDailyTime": 60, "childModeWeekendTime": 60})

        with open(os.path.join(self.directory, "elements", CHILD_MODES_LOG_FILE_NAME), encoding="utf-8") as file:
            assert all("INFO false" not in line for line in file.read().split("\n"))
