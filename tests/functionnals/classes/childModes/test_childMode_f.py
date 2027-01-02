"""extra import"""
import unittest

"""core imports"""
from classes.childModes.childMode import *

class Test_childMode_f(unittest.TestCase):
    """
        functional testing class of the ChildMode

            test list:
                a day of a child
    """

    def test_functional_day(self):
        childMode = ChildMode(childModeUserName="lea", childModeDailyTime=30, childModeWeekendTime=30, readOnly=False)
        assert childMode.add_used_time(1800) == True
        # saved then read again, as after a restart of the computer
        childMode = ChildMode.__init_from_json__(childMode.to_json())
        childMode.unlock()
        assert childMode.get_refusal_reason() == CHILD_MODE_REASON_TIME
        assert (childMode.give_time(10), childMode.get_refusal_reason(), 590 < childMode.get_remaining_time() <= 600) == (True, "", True)
