"""extra import"""
import unittest

"""core imports"""
from classes.childModes.childModeManager import *
from tests.commons.testHelpers.testSharedElements import *

class Test_childModeManager_f(SharedElementsTests, unittest.TestCase):
    """
        functional testing class of the ChildModeManager

            heritage:
                SharedElementsTests

            test list:
                the time is the same one for two programs
    """

    managerClass = ChildModeManager
    def test_functional_two_programs(self):
        other = self.create_shared_manager()
        assert self.manager.set_child_mode("lea", {"childModeDailyTime": 60, "childModeWeekendTime": 60}) == True
        assert other.count_time("lea", 1800) == self.manager.count_time("lea", 600) == True
        assert self.manager.get_remaining_time("lea") == other.get_remaining_time("lea") == 1200
