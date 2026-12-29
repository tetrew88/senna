"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userSerializationEvents.userDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_userDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserDeserialized
    target = UserTarget()
