"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightOperationErrors.userRightOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightOperationError
    target = UserRightTarget()
