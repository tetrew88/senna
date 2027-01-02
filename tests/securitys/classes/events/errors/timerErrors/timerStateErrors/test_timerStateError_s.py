"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStateErrors.timerStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerStateError
    target = TimerTarget()
