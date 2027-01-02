"""extra import"""
import unittest

"""core imports"""
from classes.childModes.childModeManager import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testSharedElements import *

class Test_childModeManager_u(SharedElementsTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the ChildModeManager

            heritage:
                SharedElementsTests
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                choice
                time
    """

    coreClass = ChildModeManager
    managerClass = ChildModeManager
    def setUp(self):
        SharedElementsTests.setUp(self)
        self.instance = self.manager

    def test_creation(self):
        assert (self.instance.managerName, self.instance.isConform, self.instance.get_child_modes()) == ("childModes", True, [])
        assert (self.instance.get_element_class(), self.instance.get_max_elements_count()) == (ChildMode, MAX_CHILD_MODES)
        assert (self.instance.get_child_mode("lea"), self.instance.get_refusal_reason("lea"), self.instance.get_remaining_time("lea")) == (None, "", CHILD_MODE_NO_LIMIT)

    def test_choice(self):
        assert self.instance.set_child_mode("lea", {"childModeDailyTime": 60, "childModeWeekendTime": 60}) == self.instance.set_child_mode("lea", {"childModeEndHour": "20:00"}) == self.instance.set_child_mode("tom", {"childModeItems": ["a"]}) == True
        childMode = self.instance.get_child_mode("lea")
        assert (childMode.childModeDailyTime, childMode.childModeEndHour, len(self.instance.get_child_modes())) == (60, "20:00", 2)
        assert self.get_events_names() == ["ChildModeRegistered", "ChildModeUpdated", "ChildModeRegistered"]
        assert (self.instance.set_child_mode("lea", {"childModeDailyTime": -1}), self.instance.set_child_mode("new", {"childModeDailyTime": -1}), self.instance.set_child_mode("new", 1), self.instance.set_child_mode("", {"childModeDailyTime": 60, "childModeWeekendTime": 60}), self.instance.set_child_mode(1, {"childModeDailyTime": 60, "childModeWeekendTime": 60})) == (False, False, False, False, False)
        assert self.get_events_names() == ["FailedUpdateChildMode"] + ["FailedRegisterChildMode"] * 4
        assert (self.instance.remove_child_mode("lea"), self.instance.remove_child_mode("lea"), self.instance.get_child_mode("lea")) == (True, False, None)
        assert self.get_events_names() == ["ChildModeUnregistered", "ChildModeNotFound"]

    def test_time(self):
        assert self.instance.set_child_mode("lea", {"childModeDailyTime": 60, "childModeWeekendTime": 60}) == True
        self.receivedEvents.clear()
        assert (self.instance.count_time("lea", 3000), self.instance.get_remaining_time("lea"), self.instance.get_refusal_reason("lea")) == (True, 600, "")
        assert self.get_events_names() == []
        # only one event at the end of the time
        assert self.instance.count_time("lea", 600) == self.instance.count_time("lea", 1) == True
        assert ([event.subEvent for event in self.receivedEvents], self.get_events_names(), self.instance.get_refusal_reason("lea")) == (["childTime"], ["ChildModeTimeFinished"], "childTime")
        assert (self.instance.give_time("lea", 15), 890 < self.instance.get_remaining_time("lea") <= 900, self.instance.get_refusal_reason("lea")) == (True, True, "")
        assert (self.instance.give_time("lea", 0), self.instance.give_time("unknown", 15), self.instance.count_time("unknown", 1), self.instance.count_time("lea", -1)) == (False, False, False, False)
        assert self.get_events_names() == ["ChildModeTimeGiven", "FailedGiveChildModeTime", "ChildModeNotFound"]
        assert self.instance.set_child_mode("lea", {"childModeState": "disabled"}) == True
        assert self.instance.count_time("lea", 1) == False
