"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightSerializationErrors.userRightSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightSerializationError
    target = UserRightTarget()
