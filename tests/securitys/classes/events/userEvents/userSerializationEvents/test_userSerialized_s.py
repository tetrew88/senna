"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userSerializationEvents.userSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_userSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserSerialized
    target = UserTarget()
