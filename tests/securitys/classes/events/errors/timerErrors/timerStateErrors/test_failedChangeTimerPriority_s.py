"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStateErrors.failedChangeTimerPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeTimerPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeTimerPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeTimerPriority
    target = TimerTarget()
