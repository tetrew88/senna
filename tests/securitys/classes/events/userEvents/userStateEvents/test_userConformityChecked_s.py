"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStateEvents.userConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_userConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserConformityChecked
    target = UserTarget()
