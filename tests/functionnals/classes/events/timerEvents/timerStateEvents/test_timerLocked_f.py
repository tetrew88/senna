"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStateEvents.timerLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerLocked
    target = TimerTarget()
