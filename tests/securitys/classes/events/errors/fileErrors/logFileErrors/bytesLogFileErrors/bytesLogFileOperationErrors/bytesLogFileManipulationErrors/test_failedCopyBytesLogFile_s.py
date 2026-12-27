"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileManipulationErrors.failedCopyBytesLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCopyBytesLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCopyBytesLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCopyBytesLogFile
    target = BytesLogFileTarget()
