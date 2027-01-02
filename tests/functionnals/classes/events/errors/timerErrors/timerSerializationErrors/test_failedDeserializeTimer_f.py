"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerSerializationErrors.failedDeserializeTimer import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeTimer_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeTimer

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeTimer
    target = TimerTarget()
