"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStorageErrors.failedLoadBytesLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadBytesLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadBytesLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadBytesLogFile
    target = BytesLogFileTarget()
