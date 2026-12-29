"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserError
    target = UserTarget()
