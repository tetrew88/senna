"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStateEvents.userDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_userDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserDisabled
    target = UserTarget()
