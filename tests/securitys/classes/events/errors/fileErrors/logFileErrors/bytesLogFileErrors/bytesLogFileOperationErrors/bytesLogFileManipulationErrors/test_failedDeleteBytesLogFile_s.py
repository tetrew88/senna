"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileManipulationErrors.failedDeleteBytesLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeleteBytesLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeleteBytesLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeleteBytesLogFile
    target = BytesLogFileTarget()
