"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userAccessEvents.userInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_userInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserInspected
    target = UserTarget()
