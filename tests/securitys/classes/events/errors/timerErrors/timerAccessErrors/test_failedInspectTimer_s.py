"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerAccessErrors.failedInspectTimer import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectTimer_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectTimer

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectTimer
    target = TimerTarget()
