"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStateEvents.userConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_userConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserConformityChecked
    target = UserTarget()
