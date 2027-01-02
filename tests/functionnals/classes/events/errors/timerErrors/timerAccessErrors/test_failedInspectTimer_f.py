"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerAccessErrors.failedInspectTimer import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectTimer_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectTimer

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectTimer
    target = TimerTarget()
