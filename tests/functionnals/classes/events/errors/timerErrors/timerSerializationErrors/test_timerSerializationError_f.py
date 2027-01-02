"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerSerializationErrors.timerSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerSerializationError
    target = TimerTarget()
