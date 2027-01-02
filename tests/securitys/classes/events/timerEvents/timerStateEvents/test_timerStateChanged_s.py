"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStateEvents.timerStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerStateChanged
    target = TimerTarget()
