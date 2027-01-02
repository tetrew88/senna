"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerMetadataErrors.failedUpdateTimerDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateTimerDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateTimerDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateTimerDescription
    target = TimerTarget()
