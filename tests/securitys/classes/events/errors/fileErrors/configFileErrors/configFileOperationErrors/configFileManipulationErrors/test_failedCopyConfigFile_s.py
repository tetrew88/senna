"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileManipulationErrors.failedCopyConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCopyConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCopyConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCopyConfigFile
    target = ConfigFileTarget()
