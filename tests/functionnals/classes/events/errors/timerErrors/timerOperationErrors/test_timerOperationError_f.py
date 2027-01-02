"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerOperationErrors.timerOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerOperationError
    target = TimerTarget()
