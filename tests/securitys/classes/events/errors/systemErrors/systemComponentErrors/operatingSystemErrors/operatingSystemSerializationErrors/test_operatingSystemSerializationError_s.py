"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemSerializationErrors.operatingSystemSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemSerializationError
    target = OperatingSystemTarget()
