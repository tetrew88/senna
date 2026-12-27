"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemMetadataErrors.operatingSystemMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemMetadataError
    target = OperatingSystemTarget()
