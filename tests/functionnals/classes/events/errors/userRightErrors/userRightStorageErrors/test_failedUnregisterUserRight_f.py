"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStorageErrors.failedUnregisterUserRight import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterUserRight_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterUserRight

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterUserRight
    target = UserRightTarget()
