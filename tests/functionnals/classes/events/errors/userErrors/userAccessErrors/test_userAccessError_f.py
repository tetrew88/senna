"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userAccessErrors.userAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserAccessError
    target = UserTarget()
