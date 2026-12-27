"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.failedLockBytesLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockBytesLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockBytesLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockBytesLogFile
    target = BytesLogFileTarget()
