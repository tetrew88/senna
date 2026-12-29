"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userComparisonEvents.userDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_userDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserDiffChecked
    target = UserTarget()
