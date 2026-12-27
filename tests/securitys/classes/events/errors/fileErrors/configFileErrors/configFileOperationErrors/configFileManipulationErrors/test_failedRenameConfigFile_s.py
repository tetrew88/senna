"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileManipulationErrors.failedRenameConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRenameConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRenameConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRenameConfigFile
    target = ConfigFileTarget()
