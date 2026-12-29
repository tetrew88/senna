"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserError
    target = UserTarget()
