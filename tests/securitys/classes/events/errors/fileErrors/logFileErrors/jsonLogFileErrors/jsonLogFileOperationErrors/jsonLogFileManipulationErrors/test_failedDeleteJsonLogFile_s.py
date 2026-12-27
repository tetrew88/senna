"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileOperationErrors.jsonLogFileManipulationErrors.failedDeleteJsonLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeleteJsonLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeleteJsonLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeleteJsonLogFile
    target = JsonLogFileTarget()
