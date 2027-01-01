"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightOperationErrors.userRightAlreadyExists import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightAlreadyExists_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightAlreadyExists

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightAlreadyExists
    target = UserRightTarget()
