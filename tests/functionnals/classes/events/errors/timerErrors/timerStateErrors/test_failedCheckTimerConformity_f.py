"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStateErrors.failedCheckTimerConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckTimerConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckTimerConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckTimerConformity
    target = TimerTarget()
