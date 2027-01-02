"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerOperationErrors.failedStartTimer import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStartTimer_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStartTimer

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStartTimer
    target = TimerTarget()
