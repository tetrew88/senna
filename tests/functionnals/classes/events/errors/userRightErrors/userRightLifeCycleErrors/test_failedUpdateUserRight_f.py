"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightLifeCycleErrors.failedUpdateUserRight import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateUserRight_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateUserRight

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateUserRight
    target = UserRightTarget()
