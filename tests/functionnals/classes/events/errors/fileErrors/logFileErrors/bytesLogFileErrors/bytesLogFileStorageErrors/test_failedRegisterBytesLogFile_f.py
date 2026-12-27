"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStorageErrors.failedRegisterBytesLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterBytesLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterBytesLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterBytesLogFile
    target = BytesLogFileTarget()
