"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerMetadataErrors.failedUpdateTimerExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateTimerExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateTimerExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateTimerExtraData
    target = TimerTarget()
