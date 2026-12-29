"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.userStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserStateError
    target = UserTarget()
