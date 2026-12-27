"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileManipulationErrors.failedMoveBytesLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedMoveBytesLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedMoveBytesLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedMoveBytesLogFile
    target = BytesLogFileTarget()
