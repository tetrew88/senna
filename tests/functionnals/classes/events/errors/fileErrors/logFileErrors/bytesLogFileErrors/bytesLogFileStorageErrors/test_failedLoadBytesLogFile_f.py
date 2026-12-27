"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStorageErrors.failedLoadBytesLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadBytesLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadBytesLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadBytesLogFile
    target = BytesLogFileTarget()
