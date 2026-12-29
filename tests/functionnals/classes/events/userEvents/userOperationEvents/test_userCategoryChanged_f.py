"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userOperationEvents.userCategoryChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_userCategoryChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserCategoryChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserCategoryChanged
    target = UserTarget()
