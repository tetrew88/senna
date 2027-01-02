"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStateErrors.timerLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerLockedError
    target = TimerTarget()
