"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStorageErrors.failedRegisterBytesLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterBytesLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterBytesLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterBytesLogFile
    target = BytesLogFileTarget()
