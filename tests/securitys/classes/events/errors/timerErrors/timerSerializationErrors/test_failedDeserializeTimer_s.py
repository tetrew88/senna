"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerSerializationErrors.failedDeserializeTimer import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeTimer_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeTimer

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeTimer
    target = TimerTarget()
