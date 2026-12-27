"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemMetadataErrors.failedUpdateOperatingSystemIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateOperatingSystemIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateOperatingSystemIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateOperatingSystemIdentity
    target = OperatingSystemTarget()
