"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightTagsEvents.userRightTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightTagAdded
    target = UserRightTarget()
