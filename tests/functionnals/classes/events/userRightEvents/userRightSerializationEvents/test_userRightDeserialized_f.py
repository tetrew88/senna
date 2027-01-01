"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightSerializationEvents.userRightDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightDeserialized
    target = UserRightTarget()
