"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightLifeCycleErrors.userRightLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightLifeCycleError
    target = UserRightTarget()
