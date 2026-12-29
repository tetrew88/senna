"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userAccessErrors.userAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_userAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserAccessDenied
    target = UserTarget()
