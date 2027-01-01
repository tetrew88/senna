"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightOperationErrors.userRightNotFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightNotFound

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightNotFound
    target = UserRightTarget()
