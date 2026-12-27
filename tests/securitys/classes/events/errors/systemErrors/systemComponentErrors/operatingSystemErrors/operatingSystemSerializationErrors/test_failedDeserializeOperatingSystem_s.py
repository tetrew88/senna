"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemSerializationErrors.failedDeserializeOperatingSystem import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeOperatingSystem_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeOperatingSystem

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeOperatingSystem
    target = OperatingSystemTarget()
