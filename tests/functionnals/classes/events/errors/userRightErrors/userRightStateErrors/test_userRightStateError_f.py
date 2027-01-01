"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.userRightStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightStateError
    target = UserRightTarget()
