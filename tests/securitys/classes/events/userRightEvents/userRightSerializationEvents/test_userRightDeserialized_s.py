"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightSerializationEvents.userRightDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightDeserialized
    target = UserRightTarget()
