"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStorageErrors.failedRegisterUserRight import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterUserRight_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterUserRight

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterUserRight
    target = UserRightTarget()
