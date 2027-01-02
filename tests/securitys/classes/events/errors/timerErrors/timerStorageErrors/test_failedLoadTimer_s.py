"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStorageErrors.failedLoadTimer import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadTimer_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadTimer

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadTimer
    target = TimerTarget()
