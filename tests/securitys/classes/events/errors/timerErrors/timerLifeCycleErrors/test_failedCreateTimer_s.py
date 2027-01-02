"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerLifeCycleErrors.failedCreateTimer import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateTimer_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateTimer

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateTimer
    target = TimerTarget()
