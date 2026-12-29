"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userOperationErrors.userOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserOperationError
    target = UserTarget()
