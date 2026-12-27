"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileMetadataErrors.failedUpdateBytesLogFileDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateBytesLogFileDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateBytesLogFileDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateBytesLogFileDescription
    target = BytesLogFileTarget()
