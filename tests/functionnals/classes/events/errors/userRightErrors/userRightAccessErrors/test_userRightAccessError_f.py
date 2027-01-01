"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightAccessErrors.userRightAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightAccessError
    target = UserRightTarget()
