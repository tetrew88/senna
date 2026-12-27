"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemSerializationErrors.failedDeserializeOperatingSystem import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeOperatingSystem_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeOperatingSystem

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeOperatingSystem
    target = OperatingSystemTarget()
