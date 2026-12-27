"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileOperationErrors.bytesConfigFileManipulationErrors.failedCopyBytesConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCopyBytesConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCopyBytesConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCopyBytesConfigFile
    target = BytesConfigFileTarget()
