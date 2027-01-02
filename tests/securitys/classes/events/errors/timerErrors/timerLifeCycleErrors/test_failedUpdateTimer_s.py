"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerLifeCycleErrors.failedUpdateTimer import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateTimer_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateTimer

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateTimer
    target = TimerTarget()
