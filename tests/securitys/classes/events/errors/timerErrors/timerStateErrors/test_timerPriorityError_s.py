"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStateErrors.timerPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerPriorityError
    target = TimerTarget()
