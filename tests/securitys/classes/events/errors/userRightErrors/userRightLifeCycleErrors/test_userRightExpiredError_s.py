"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightLifeCycleErrors.userRightExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightExpiredError
    target = UserRightTarget()
