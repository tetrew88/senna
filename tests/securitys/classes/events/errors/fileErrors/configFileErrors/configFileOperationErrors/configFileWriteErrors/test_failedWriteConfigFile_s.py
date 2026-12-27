"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileWriteErrors.failedWriteConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedWriteConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedWriteConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedWriteConfigFile
    target = ConfigFileTarget()
