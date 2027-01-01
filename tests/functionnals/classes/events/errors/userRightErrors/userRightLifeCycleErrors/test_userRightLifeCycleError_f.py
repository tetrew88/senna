"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightLifeCycleErrors.userRightLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightLifeCycleError
    target = UserRightTarget()
