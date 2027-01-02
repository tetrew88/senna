"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerSerializationErrors.failedSerializeTimer import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeTimer_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeTimer

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeTimer
    target = TimerTarget()
