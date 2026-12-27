"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileSerializationErrors.failedSerializeBytesLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeBytesLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeBytesLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeBytesLogFile
    target = BytesLogFileTarget()
