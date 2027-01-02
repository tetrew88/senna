"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userOperationEvents.userPersonChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_userPersonChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserPersonChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserPersonChanged
    target = UserTarget()
