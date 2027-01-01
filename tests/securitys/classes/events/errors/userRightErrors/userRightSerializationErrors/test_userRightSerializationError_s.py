"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightSerializationErrors.userRightSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightSerializationError
    target = UserRightTarget()
