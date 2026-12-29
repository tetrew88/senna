"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.userPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserPriorityError
    target = UserTarget()
