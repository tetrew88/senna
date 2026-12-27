"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileOperationErrors.jsonLogFileWriteErrors.failedWriteJsonLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedWriteJsonLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedWriteJsonLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedWriteJsonLogFile
    target = JsonLogFileTarget()
