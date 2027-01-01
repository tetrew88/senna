"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.userRightPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightPriorityError
    target = UserRightTarget()
