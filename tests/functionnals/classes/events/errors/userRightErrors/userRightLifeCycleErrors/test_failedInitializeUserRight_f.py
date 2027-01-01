"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightLifeCycleErrors.failedInitializeUserRight import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeUserRight_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeUserRight

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeUserRight
    target = UserRightTarget()
