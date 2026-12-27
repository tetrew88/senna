"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileMetadataErrors.bytesConfigFileMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileMetadataError
    target = BytesConfigFileTarget()
