"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightTagsEvents.userRightTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightTagAdded
    target = UserRightTarget()
