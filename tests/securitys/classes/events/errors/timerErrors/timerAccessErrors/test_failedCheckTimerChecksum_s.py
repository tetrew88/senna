"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerAccessErrors.failedCheckTimerChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckTimerChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckTimerChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckTimerChecksum
    target = TimerTarget()
