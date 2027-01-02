"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStateErrors.timerActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerActiveError
    target = TimerTarget()
