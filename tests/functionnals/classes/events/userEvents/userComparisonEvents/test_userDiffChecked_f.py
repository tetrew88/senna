"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userComparisonEvents.userDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_userDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserDiffChecked
    target = UserTarget()
