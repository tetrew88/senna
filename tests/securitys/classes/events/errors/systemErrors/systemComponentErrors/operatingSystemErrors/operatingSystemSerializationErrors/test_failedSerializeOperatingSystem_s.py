"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemSerializationErrors.failedSerializeOperatingSystem import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeOperatingSystem_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeOperatingSystem

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeOperatingSystem
    target = OperatingSystemTarget()
