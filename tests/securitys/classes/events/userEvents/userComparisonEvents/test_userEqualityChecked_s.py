"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userComparisonEvents.userEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_userEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserEqualityChecked
    target = UserTarget()
