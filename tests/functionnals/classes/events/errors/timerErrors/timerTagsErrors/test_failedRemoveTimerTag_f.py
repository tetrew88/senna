"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerTagsErrors.failedRemoveTimerTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveTimerTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveTimerTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveTimerTag
    target = TimerTarget()
