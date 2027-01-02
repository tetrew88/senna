"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerOperationErrors.failedResetTimer import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetTimer_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetTimer

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetTimer
    target = TimerTarget()
