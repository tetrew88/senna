"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.userPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserPriorityError
    target = UserTarget()
