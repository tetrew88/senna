"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStorageErrors.failedSaveBytesLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveBytesLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveBytesLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveBytesLogFile
    target = BytesLogFileTarget()
