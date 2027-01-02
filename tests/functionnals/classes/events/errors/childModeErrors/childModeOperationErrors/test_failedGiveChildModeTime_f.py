"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeOperationErrors.failedGiveChildModeTime import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedGiveChildModeTime_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedGiveChildModeTime

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedGiveChildModeTime
    target = ChildModeTarget()
