"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStateErrors.failedCheckTimerConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckTimerConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckTimerConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckTimerConformity
    target = TimerTarget()
