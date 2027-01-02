"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStateErrors.timerReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerReadOnlyError
    target = TimerTarget()
