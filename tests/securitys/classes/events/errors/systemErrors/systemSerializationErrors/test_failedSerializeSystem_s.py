"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemSerializationErrors.failedSerializeSystem import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeSystem_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeSystem

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeSystem
    target = SystemTarget()
