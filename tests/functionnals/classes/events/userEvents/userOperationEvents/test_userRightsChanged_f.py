"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userOperationEvents.userRightsChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightsChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightsChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightsChanged
    target = UserTarget()
