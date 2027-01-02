"""extra import"""
import unittest

"""core imports"""
from classes.timers.timer import *

class Test_timer_f(unittest.TestCase):
    """
        functional testing class of the Timer

            test list:
                a running timer copied in json keeps its end
    """

    def test_functional_json(self):
        timer = Timer(timerName="pasta", timerDuration=600, readOnly=False)
        assert timer.start() == True
        copiedTimer = Timer.__init_from_json__(timer.to_json())
        assert (copiedTimer.timerName, copiedTimer.timerEndDate, copiedTimer.timerState) == ("pasta", timer.timerEndDate, "running")
        assert abs(copiedTimer.get_remaining_time() - timer.get_remaining_time()) < 1
