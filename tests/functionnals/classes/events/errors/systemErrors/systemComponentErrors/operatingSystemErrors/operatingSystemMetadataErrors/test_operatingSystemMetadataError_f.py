"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemMetadataErrors.operatingSystemMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemMetadataError
    target = OperatingSystemTarget()
