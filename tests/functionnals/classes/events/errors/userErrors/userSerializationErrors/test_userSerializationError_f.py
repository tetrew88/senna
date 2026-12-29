"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userSerializationErrors.userSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserSerializationError
    target = UserTarget()
