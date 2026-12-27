"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileMetadataErrors.failedUpdateBytesLogFileExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateBytesLogFileExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateBytesLogFileExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateBytesLogFileExtraData
    target = BytesLogFileTarget()
