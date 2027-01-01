"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightLifeCycleErrors.userRightExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightExpiredError
    target = UserRightTarget()
