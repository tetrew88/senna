"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.failedLockBytesLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockBytesLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockBytesLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockBytesLogFile
    target = BytesLogFileTarget()
