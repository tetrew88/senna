"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStateErrors.timerUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerUnlockedError
    target = TimerTarget()
