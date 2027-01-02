"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStateErrors.failedActivateTimer import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateTimer_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateTimer

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateTimer
    target = TimerTarget()
