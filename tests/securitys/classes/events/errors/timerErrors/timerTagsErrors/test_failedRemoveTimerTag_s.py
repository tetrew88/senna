"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerTagsErrors.failedRemoveTimerTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveTimerTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveTimerTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveTimerTag
    target = TimerTarget()
