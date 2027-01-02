"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStateErrors.timerStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerStateError
    target = TimerTarget()
