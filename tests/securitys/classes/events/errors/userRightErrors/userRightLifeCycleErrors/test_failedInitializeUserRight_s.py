"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightLifeCycleErrors.failedInitializeUserRight import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeUserRight_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeUserRight

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeUserRight
    target = UserRightTarget()
