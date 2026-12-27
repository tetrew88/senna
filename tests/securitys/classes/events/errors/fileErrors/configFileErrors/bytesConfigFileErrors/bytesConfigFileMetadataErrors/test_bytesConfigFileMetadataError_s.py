"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileMetadataErrors.bytesConfigFileMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileMetadataError
    target = BytesConfigFileTarget()
