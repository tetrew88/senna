"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStateErrors.timerInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerInactiveError
    target = TimerTarget()
