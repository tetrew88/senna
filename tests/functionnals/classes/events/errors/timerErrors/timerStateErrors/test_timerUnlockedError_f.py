"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStateErrors.timerUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerUnlockedError
    target = TimerTarget()
