"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStorageErrors.failedLoadTimer import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadTimer_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadTimer

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadTimer
    target = TimerTarget()
