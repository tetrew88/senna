"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStorageErrors.failedUnregisterTimer import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterTimer_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterTimer

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterTimer
    target = TimerTarget()
