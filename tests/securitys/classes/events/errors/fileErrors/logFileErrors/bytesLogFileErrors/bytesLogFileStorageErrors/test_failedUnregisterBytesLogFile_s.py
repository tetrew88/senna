"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStorageErrors.failedUnregisterBytesLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterBytesLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterBytesLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterBytesLogFile
    target = BytesLogFileTarget()
