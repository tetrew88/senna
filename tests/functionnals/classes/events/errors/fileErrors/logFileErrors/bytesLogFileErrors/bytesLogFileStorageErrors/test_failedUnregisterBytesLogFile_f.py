"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStorageErrors.failedUnregisterBytesLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterBytesLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterBytesLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterBytesLogFile
    target = BytesLogFileTarget()
