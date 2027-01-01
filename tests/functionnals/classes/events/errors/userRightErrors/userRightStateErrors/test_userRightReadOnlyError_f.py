"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.userRightReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightReadOnlyError
    target = UserRightTarget()
