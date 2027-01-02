"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerSerializationErrors.timerSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerSerializationError
    target = TimerTarget()
