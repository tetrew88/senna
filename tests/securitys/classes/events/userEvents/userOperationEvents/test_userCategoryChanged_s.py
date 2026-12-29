"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userOperationEvents.userCategoryChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_userCategoryChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserCategoryChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserCategoryChanged
    target = UserTarget()
