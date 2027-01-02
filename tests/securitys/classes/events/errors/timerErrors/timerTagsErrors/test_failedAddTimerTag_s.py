"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerTagsErrors.failedAddTimerTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddTimerTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddTimerTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddTimerTag
    target = TimerTarget()
