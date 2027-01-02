"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerTagsErrors.failedUpdateTimerTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateTimerTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateTimerTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateTimerTags
    target = TimerTarget()
