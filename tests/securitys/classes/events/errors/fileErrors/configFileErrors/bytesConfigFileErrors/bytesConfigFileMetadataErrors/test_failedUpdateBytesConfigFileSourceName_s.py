"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileMetadataErrors.failedUpdateBytesConfigFileSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateBytesConfigFileSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateBytesConfigFileSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateBytesConfigFileSourceName
    target = BytesConfigFileTarget()
