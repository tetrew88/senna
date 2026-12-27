"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemSerializationErrors.failedDeserializeSystem import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeSystem_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeSystem

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeSystem
    target = SystemTarget()
