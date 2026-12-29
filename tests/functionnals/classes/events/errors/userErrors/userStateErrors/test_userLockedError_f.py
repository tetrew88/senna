"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.userLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserLockedError
    target = UserTarget()
