"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileWriteErrors.failedAppendBytesLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAppendBytesLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAppendBytesLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAppendBytesLogFile
    target = BytesLogFileTarget()
