"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeOperationErrors.failedGiveChildModeTime import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGiveChildModeTime_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGiveChildModeTime

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGiveChildModeTime
    target = ChildModeTarget()
