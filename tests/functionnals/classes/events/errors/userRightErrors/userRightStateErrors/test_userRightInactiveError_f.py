"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.userRightInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightInactiveError
    target = UserRightTarget()
