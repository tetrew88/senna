"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightLifeCycleErrors.failedCreateUserRight import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateUserRight_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateUserRight

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateUserRight
    target = UserRightTarget()
