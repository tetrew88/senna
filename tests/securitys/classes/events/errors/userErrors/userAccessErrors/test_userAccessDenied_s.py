"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userAccessErrors.userAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_userAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserAccessDenied
    target = UserTarget()
