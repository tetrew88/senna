"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStateEvents.timerLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerLocked
    target = TimerTarget()
