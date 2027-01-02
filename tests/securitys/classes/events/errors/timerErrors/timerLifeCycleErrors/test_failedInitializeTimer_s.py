"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerLifeCycleErrors.failedInitializeTimer import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeTimer_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeTimer

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeTimer
    target = TimerTarget()
