"""extra import"""
import unittest

"""core imports"""
from classes.childModes.childMode import *

class Test_childMode_s(unittest.TestCase):
    """
        security testing class of the ChildMode

            test list:
                a given time is never endless
                a locked child mode changes nothing
    """

    def test_security_given_time(self):
        # written by hand, or clock put back of one year
        childMode = ChildMode(childModeDailyTime=1, childModeWeekendTime=1, childModeAllowedUntil="2999-01-01T00:00:00+00:00")
        assert childMode.get_given_time() == MAX_CHILD_MODE_TIME * 60

    def test_security_locked(self):
        childMode = ChildMode(childModeDailyTime=1, childModeWeekendTime=1)
        assert (childMode.add_used_time(10), childMode.give_time(10), childMode.childModeUsedTime, childMode.childModeAllowedUntil) == (False, False, 0, "")
