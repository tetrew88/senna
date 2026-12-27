"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileWriteErrors.failedWriteBytesLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedWriteBytesLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedWriteBytesLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedWriteBytesLogFile
    target = BytesLogFileTarget()
