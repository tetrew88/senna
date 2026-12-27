"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileOperationErrors.bytesConfigFileManipulationErrors.failedDeleteBytesConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeleteBytesConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeleteBytesConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeleteBytesConfigFile
    target = BytesConfigFileTarget()
