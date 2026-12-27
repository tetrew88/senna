"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileOperationErrors.jsonConfigFileWriteErrors.failedWriteJsonConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedWriteJsonConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedWriteJsonConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedWriteJsonConfigFile
    target = JsonConfigFileTarget()
