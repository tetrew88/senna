"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileWriteErrors.failedAppendConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAppendConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAppendConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAppendConfigFile
    target = ConfigFileTarget()
