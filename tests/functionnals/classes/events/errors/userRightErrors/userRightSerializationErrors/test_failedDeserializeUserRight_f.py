"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightSerializationErrors.failedDeserializeUserRight import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeUserRight_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeUserRight

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeUserRight
    target = UserRightTarget()
