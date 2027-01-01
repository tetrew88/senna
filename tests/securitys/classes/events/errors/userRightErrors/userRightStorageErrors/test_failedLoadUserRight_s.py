"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStorageErrors.failedLoadUserRight import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadUserRight_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadUserRight

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadUserRight
    target = UserRightTarget()
