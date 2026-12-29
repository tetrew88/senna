"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userAccessEvents.userInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_userInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserInspected
    target = UserTarget()
