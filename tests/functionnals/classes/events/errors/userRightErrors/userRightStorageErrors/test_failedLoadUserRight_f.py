"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStorageErrors.failedLoadUserRight import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadUserRight_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadUserRight

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadUserRight
    target = UserRightTarget()
