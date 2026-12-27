"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedAnalyzeBytesLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAnalyzeBytesLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAnalyzeBytesLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAnalyzeBytesLogFile
    target = BytesLogFileTarget()
