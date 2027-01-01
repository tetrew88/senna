"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightLifeCycleErrors.failedCloneUserRight import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneUserRight_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneUserRight

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneUserRight
    target = UserRightTarget()
