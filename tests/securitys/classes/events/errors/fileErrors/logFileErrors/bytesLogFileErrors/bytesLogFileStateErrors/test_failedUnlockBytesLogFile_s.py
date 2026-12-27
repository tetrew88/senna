"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.failedUnlockBytesLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockBytesLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockBytesLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockBytesLogFile
    target = BytesLogFileTarget()
