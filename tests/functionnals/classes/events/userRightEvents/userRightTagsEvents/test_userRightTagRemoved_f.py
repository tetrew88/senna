"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightTagsEvents.userRightTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightTagRemoved
    target = UserRightTarget()
