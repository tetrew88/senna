"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemMetadataErrors.failedUpdateOperatingSystemIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateOperatingSystemIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateOperatingSystemIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateOperatingSystemIdentity
    target = OperatingSystemTarget()
