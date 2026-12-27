"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileOperationErrors.logFileWriteErrors.failedWriteLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedWriteLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedWriteLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedWriteLogFile
    target = LogFileTarget()
