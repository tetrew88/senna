"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerTagsErrors.failedAddTimerTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddTimerTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddTimerTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddTimerTag
    target = TimerTarget()
