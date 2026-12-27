"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileOperationErrors.jsonLogFileManipulationErrors.failedRotateJsonLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRotateJsonLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRotateJsonLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRotateJsonLogFile
    target = JsonLogFileTarget()
