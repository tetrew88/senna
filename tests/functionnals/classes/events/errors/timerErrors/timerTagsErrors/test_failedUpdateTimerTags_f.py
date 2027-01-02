"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerTagsErrors.failedUpdateTimerTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateTimerTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateTimerTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateTimerTags
    target = TimerTarget()
