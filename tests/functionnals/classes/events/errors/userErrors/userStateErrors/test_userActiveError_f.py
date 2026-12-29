"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.userActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserActiveError
    target = UserTarget()
