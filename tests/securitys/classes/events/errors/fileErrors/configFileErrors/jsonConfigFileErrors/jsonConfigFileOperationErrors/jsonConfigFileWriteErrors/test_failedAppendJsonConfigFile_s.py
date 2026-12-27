"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileOperationErrors.jsonConfigFileWriteErrors.failedAppendJsonConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAppendJsonConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAppendJsonConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAppendJsonConfigFile
    target = JsonConfigFileTarget()
