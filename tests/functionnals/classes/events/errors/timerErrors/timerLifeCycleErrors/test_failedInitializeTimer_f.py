"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerLifeCycleErrors.failedInitializeTimer import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeTimer_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeTimer

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeTimer
    target = TimerTarget()
