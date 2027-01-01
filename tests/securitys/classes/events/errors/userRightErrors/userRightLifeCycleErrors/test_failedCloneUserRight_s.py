"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightLifeCycleErrors.failedCloneUserRight import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneUserRight_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneUserRight

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneUserRight
    target = UserRightTarget()
