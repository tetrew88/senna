"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.userRightPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightPriorityError
    target = UserRightTarget()
