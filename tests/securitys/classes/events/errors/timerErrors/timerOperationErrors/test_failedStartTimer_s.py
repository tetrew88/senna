"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerOperationErrors.failedStartTimer import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStartTimer_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStartTimer

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStartTimer
    target = TimerTarget()
