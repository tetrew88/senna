"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileSerializationErrors.failedDeserializeBytesLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeBytesLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeBytesLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeBytesLogFile
    target = BytesLogFileTarget()
