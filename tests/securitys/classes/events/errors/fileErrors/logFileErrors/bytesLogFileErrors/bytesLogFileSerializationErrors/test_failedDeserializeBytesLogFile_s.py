"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileSerializationErrors.failedDeserializeBytesLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeBytesLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeBytesLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeBytesLogFile
    target = BytesLogFileTarget()
