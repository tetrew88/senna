"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileOperationErrors.logFileManipulationErrors.failedRenameLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRenameLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRenameLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRenameLogFile
    target = LogFileTarget()
