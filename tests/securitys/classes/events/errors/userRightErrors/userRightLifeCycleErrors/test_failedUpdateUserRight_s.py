"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightLifeCycleErrors.failedUpdateUserRight import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateUserRight_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateUserRight

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateUserRight
    target = UserRightTarget()
