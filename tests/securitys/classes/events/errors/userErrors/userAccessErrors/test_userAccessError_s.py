"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userAccessErrors.userAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserAccessError
    target = UserTarget()
