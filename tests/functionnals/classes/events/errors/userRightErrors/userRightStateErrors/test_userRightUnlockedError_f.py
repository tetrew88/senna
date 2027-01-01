"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.userRightUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightUnlockedError
    target = UserRightTarget()
