"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStateErrors.timerPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerPriorityError
    target = TimerTarget()
