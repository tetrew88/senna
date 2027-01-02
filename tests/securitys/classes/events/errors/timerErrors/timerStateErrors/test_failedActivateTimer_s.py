"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStateErrors.failedActivateTimer import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateTimer_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateTimer

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateTimer
    target = TimerTarget()
