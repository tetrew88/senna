"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightLifeCycleErrors.failedCreateUserRight import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateUserRight_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateUserRight

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateUserRight
    target = UserRightTarget()
