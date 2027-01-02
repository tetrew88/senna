"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerLifeCycleErrors.failedCloneTimer import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneTimer_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneTimer

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneTimer
    target = TimerTarget()
