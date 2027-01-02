"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerMetadataErrors.failedUpdateTimerIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateTimerIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateTimerIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateTimerIdentity
    target = TimerTarget()
