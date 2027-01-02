"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerAccessEvents.timerInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerInspected
    target = TimerTarget()
