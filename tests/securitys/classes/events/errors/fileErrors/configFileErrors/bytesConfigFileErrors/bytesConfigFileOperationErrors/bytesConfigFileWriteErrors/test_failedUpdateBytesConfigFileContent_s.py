"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileOperationErrors.bytesConfigFileWriteErrors.failedUpdateBytesConfigFileContent import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateBytesConfigFileContent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateBytesConfigFileContent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateBytesConfigFileContent
    target = BytesConfigFileTarget()
