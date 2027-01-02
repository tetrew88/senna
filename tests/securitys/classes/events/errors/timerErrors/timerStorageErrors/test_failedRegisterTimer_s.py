"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStorageErrors.failedRegisterTimer import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterTimer_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterTimer

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterTimer
    target = TimerTarget()
