"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileMetadataErrors.jsonConfigFileMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileMetadataError
    target = JsonConfigFileTarget()
