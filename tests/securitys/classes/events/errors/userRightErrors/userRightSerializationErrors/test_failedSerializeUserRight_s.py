"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightSerializationErrors.failedSerializeUserRight import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeUserRight_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeUserRight

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeUserRight
    target = UserRightTarget()
