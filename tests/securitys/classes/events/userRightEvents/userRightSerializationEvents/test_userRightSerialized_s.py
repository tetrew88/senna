"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightSerializationEvents.userRightSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightSerialized
    target = UserRightTarget()
