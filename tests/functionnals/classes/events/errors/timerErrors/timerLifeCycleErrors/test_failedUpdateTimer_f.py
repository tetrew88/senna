"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerLifeCycleErrors.failedUpdateTimer import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateTimer_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateTimer

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateTimer
    target = TimerTarget()
