"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerAccessErrors.invalidTimerChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidTimerChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidTimerChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidTimerChecksum
    target = TimerTarget()
