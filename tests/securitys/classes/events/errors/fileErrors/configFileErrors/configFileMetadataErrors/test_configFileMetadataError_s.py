"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileMetadataErrors.configFileMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileMetadataError
    target = ConfigFileTarget()
