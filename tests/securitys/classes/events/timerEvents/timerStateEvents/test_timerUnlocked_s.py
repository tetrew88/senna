"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStateEvents.timerUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerUnlocked
    target = TimerTarget()
