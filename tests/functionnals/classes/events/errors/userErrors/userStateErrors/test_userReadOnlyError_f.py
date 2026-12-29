"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.userReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserReadOnlyError
    target = UserTarget()
