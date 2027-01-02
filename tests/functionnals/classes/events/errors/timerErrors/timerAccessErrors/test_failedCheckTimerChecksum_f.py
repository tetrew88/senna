"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerAccessErrors.failedCheckTimerChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckTimerChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckTimerChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckTimerChecksum
    target = TimerTarget()
