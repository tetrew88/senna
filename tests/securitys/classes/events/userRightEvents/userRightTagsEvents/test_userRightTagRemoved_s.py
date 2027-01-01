"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightTagsEvents.userRightTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightTagRemoved
    target = UserRightTarget()
