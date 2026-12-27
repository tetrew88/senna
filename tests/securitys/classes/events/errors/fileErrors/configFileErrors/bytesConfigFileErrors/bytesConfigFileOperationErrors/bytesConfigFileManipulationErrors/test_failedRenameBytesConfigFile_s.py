"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileOperationErrors.bytesConfigFileManipulationErrors.failedRenameBytesConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRenameBytesConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRenameBytesConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRenameBytesConfigFile
    target = BytesConfigFileTarget()
