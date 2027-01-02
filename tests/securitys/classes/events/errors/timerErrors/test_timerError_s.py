"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerError import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerError
    target = TimerTarget()
