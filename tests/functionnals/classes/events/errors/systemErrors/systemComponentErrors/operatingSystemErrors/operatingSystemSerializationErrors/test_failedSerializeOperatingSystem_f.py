"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemSerializationErrors.failedSerializeOperatingSystem import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeOperatingSystem_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeOperatingSystem

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeOperatingSystem
    target = OperatingSystemTarget()
