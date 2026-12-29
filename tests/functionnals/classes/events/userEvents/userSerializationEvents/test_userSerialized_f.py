"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userSerializationEvents.userSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_userSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserSerialized
    target = UserTarget()
