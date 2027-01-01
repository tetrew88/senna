"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStorageErrors.failedSaveUserRight import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveUserRight_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveUserRight

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveUserRight
    target = UserRightTarget()
