"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.userRightLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightLockedError
    target = UserRightTarget()
