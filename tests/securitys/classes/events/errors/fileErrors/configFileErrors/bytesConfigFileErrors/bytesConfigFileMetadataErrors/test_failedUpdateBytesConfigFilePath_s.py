"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileMetadataErrors.failedUpdateBytesConfigFilePath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateBytesConfigFilePath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateBytesConfigFilePath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateBytesConfigFilePath
    target = BytesConfigFileTarget()
