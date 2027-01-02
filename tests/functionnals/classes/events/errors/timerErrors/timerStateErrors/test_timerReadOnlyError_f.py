"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStateErrors.timerReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerReadOnlyError
    target = TimerTarget()
