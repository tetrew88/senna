"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.failedUnlockBytesLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockBytesLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockBytesLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockBytesLogFile
    target = BytesLogFileTarget()
