"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileMetadataErrors.failedUpdateBytesConfigFileDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateBytesConfigFileDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateBytesConfigFileDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateBytesConfigFileDescription
    target = BytesConfigFileTarget()
