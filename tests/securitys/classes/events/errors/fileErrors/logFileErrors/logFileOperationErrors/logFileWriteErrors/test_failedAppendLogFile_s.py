"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileOperationErrors.logFileWriteErrors.failedAppendLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAppendLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAppendLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAppendLogFile
    target = LogFileTarget()
