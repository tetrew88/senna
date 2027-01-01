"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightAccessEvents.userRightInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightInspected
    target = UserRightTarget()
