"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStateEvents.userRightConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightConformityChecked
    target = UserRightTarget()
