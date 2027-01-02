"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStateEvents.timerUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerUnlocked
    target = TimerTarget()
