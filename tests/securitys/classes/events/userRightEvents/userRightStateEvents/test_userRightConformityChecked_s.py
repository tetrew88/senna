"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStateEvents.userRightConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightConformityChecked
    target = UserRightTarget()
