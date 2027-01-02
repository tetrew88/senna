"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerMetadataErrors.failedUpdateTimerIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateTimerIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateTimerIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateTimerIdentity
    target = TimerTarget()
