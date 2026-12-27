"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileOperationErrors.jsonConfigFileManipulationErrors.failedCopyJsonConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCopyJsonConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCopyJsonConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCopyJsonConfigFile
    target = JsonConfigFileTarget()
