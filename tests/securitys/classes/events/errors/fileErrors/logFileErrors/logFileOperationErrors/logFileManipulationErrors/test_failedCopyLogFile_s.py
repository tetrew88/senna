"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileOperationErrors.logFileManipulationErrors.failedCopyLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCopyLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCopyLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCopyLogFile
    target = LogFileTarget()
