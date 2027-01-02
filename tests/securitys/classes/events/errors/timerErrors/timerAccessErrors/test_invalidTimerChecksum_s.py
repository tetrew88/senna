"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerAccessErrors.invalidTimerChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidTimerChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidTimerChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidTimerChecksum
    target = TimerTarget()
