"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStorageErrors.failedUnregisterTimer import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterTimer_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterTimer

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterTimer
    target = TimerTarget()
