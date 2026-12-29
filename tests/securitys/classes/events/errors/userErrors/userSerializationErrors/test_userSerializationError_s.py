"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userSerializationErrors.userSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserSerializationError
    target = UserTarget()
