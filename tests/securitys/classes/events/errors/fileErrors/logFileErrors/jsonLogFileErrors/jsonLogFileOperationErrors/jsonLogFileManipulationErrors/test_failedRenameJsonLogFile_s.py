"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileOperationErrors.jsonLogFileManipulationErrors.failedRenameJsonLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRenameJsonLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRenameJsonLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRenameJsonLogFile
    target = JsonLogFileTarget()
