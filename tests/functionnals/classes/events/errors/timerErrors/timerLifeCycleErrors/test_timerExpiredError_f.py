"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerLifeCycleErrors.timerExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerExpiredError
    target = TimerTarget()
