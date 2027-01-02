"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerLifeCycleErrors.timerExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerExpiredError
    target = TimerTarget()
