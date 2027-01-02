"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerLifeCycleErrors.failedCreateTimer import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateTimer_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateTimer

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateTimer
    target = TimerTarget()
