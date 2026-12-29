"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userComparisonEvents.userEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_userEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserEqualityChecked
    target = UserTarget()
