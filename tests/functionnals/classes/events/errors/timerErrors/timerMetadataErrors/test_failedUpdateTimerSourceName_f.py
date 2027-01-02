"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerMetadataErrors.failedUpdateTimerSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateTimerSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateTimerSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateTimerSourceName
    target = TimerTarget()
