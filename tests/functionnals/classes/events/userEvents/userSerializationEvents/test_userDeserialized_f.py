"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userSerializationEvents.userDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_userDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserDeserialized
    target = UserTarget()
