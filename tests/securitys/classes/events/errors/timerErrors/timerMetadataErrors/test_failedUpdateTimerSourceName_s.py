"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerMetadataErrors.failedUpdateTimerSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateTimerSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateTimerSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateTimerSourceName
    target = TimerTarget()
