"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.userRightActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightActiveError
    target = UserRightTarget()
