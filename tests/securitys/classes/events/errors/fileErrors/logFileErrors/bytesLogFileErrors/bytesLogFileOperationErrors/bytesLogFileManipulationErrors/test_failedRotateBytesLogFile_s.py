"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileManipulationErrors.failedRotateBytesLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRotateBytesLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRotateBytesLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRotateBytesLogFile
    target = BytesLogFileTarget()
