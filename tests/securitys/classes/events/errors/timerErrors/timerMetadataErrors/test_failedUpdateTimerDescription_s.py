"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerMetadataErrors.failedUpdateTimerDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateTimerDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateTimerDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateTimerDescription
    target = TimerTarget()
