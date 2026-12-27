"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileManipulationErrors.failedRenameBytesLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRenameBytesLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRenameBytesLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRenameBytesLogFile
    target = BytesLogFileTarget()
