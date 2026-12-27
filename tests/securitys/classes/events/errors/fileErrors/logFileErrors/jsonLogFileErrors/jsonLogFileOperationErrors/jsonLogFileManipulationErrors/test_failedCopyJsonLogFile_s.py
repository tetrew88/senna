"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileOperationErrors.jsonLogFileManipulationErrors.failedCopyJsonLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCopyJsonLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCopyJsonLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCopyJsonLogFile
    target = JsonLogFileTarget()
