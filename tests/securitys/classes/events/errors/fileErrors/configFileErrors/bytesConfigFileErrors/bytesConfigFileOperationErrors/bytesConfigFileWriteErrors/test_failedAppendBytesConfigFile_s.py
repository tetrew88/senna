"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileOperationErrors.bytesConfigFileWriteErrors.failedAppendBytesConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAppendBytesConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAppendBytesConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAppendBytesConfigFile
    target = BytesConfigFileTarget()
