"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStorageErrors.failedRegisterUserRight import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterUserRight_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterUserRight

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterUserRight
    target = UserRightTarget()
