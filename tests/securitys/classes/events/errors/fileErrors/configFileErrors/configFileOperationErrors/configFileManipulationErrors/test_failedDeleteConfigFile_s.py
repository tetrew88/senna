"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileManipulationErrors.failedDeleteConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeleteConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeleteConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeleteConfigFile
    target = ConfigFileTarget()
