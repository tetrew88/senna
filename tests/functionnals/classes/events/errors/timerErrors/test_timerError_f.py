"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerError import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerError
    target = TimerTarget()
