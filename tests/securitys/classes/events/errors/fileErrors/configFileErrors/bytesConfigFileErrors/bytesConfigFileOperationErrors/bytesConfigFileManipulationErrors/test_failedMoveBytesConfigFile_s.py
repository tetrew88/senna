"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileOperationErrors.bytesConfigFileManipulationErrors.failedMoveBytesConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedMoveBytesConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedMoveBytesConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedMoveBytesConfigFile
    target = BytesConfigFileTarget()
