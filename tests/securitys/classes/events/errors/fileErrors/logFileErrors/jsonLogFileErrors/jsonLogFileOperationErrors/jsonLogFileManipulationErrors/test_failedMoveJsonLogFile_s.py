"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileOperationErrors.jsonLogFileManipulationErrors.failedMoveJsonLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedMoveJsonLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedMoveJsonLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedMoveJsonLogFile
    target = JsonLogFileTarget()
