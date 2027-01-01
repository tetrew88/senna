"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightSerializationEvents.userRightSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightSerialized
    target = UserRightTarget()
