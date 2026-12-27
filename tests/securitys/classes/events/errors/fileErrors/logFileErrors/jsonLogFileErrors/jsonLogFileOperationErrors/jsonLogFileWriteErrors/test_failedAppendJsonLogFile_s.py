"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileOperationErrors.jsonLogFileWriteErrors.failedAppendJsonLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAppendJsonLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAppendJsonLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAppendJsonLogFile
    target = JsonLogFileTarget()
