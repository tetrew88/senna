"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerOperationErrors.timerOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerOperationError
    target = TimerTarget()
