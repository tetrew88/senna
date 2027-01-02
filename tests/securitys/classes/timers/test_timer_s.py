"""extra import"""
import unittest

"""core imports"""
from classes.timers.timer import *

class Test_timer_s(unittest.TestCase):
    """
        security testing class of the Timer

            test list:
                a name can not write a false line in the log
                a duration can not block the program
    """

    def test_security_false_line(self):
        for name in ("pasta\n2027-01-02 INFO false", "pasta\r", "pasta\x1b[0m"):
            with self.assertRaises(TypeError):
                Timer(timerName=name)

    def test_security_duration(self):
        for duration in (10 ** 30, -10 ** 30, float("inf")):
            with self.assertRaises(TypeError):
                Timer(timerDuration=duration)
