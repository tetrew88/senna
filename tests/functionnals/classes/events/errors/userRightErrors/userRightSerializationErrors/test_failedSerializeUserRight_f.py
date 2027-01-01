"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightSerializationErrors.failedSerializeUserRight import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeUserRight_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeUserRight

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeUserRight
    target = UserRightTarget()
