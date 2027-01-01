"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userOperationEvents.userRightsChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightsChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightsChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightsChanged
    target = UserTarget()
