"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerSerializationErrors.failedSerializeTimer import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeTimer_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeTimer

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeTimer
    target = TimerTarget()
