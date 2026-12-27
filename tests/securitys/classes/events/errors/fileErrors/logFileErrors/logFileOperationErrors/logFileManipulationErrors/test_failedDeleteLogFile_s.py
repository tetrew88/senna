"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileOperationErrors.logFileManipulationErrors.failedDeleteLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeleteLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeleteLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeleteLogFile
    target = LogFileTarget()
