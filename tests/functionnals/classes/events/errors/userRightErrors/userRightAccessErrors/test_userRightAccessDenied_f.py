"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightAccessErrors.userRightAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightAccessDenied
    target = UserRightTarget()
