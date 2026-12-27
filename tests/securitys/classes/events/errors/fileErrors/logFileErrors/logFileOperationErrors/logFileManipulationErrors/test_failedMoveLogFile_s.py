"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileOperationErrors.logFileManipulationErrors.failedMoveLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedMoveLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedMoveLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedMoveLogFile
    target = LogFileTarget()
