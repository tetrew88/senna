"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileManipulationErrors.failedMoveConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedMoveConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedMoveConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedMoveConfigFile
    target = ConfigFileTarget()
