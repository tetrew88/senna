"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightSerializationErrors.failedDeserializeUserRight import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeUserRight_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeUserRight

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeUserRight
    target = UserRightTarget()
