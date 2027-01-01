"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStorageErrors.failedSaveUserRight import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveUserRight_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveUserRight

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveUserRight
    target = UserRightTarget()
