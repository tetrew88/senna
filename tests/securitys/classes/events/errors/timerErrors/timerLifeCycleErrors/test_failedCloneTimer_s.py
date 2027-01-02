"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerLifeCycleErrors.failedCloneTimer import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneTimer_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneTimer

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneTimer
    target = TimerTarget()
