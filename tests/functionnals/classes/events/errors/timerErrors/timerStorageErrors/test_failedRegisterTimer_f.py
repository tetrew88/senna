"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStorageErrors.failedRegisterTimer import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterTimer_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterTimer

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterTimer
    target = TimerTarget()
