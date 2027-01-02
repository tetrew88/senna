"""extra import"""
import unittest

"""core imports"""
from classes.timers.timerManager import *
from tests.commons.testHelpers.testSharedElements import *

class Test_timerManager_s(SharedElementsTests, unittest.TestCase):
    """
        security testing class of the TimerManager

            heritage:
                SharedElementsTests

            test list:
                the number of timers is limited
                an error in the on_event of a mod does not prevent the end of a timer
    """

    managerClass = TimerManager

    def test_security_limit(self):
        for index in range(MAX_TIMERS):
            assert self.manager.add_timer(Timer(timerName=f"timer {index}")) == True

        assert (self.manager.launch_timer("one more", 60), self.receivedEvents[-1].subEvent, len(self.manager.get_timers())) == (None, SHARED_ELEMENT_TOO_MANY, MAX_TIMERS)

    def test_security_crashed_mod(self):
        def on_event(event):
            raise RuntimeError("error of the mod")

        self.manager.on_event = on_event
        timerUuid = self.manager.launch_timer("pasta", 600).uuid
        assert self.manager.update_element(timerUuid, {"timerEndDate": "2026-01-01T00:00:00+00:00"}) == True
        assert (len(self.manager.finish_timers()), self.manager.get_timer(timerUuid).timerState) == (1, "finished")
