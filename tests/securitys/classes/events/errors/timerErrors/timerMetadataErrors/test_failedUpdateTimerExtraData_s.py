"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerMetadataErrors.failedUpdateTimerExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateTimerExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateTimerExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateTimerExtraData
    target = TimerTarget()
