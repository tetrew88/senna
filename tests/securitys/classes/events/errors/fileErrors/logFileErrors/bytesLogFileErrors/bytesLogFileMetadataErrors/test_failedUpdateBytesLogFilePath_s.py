"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileMetadataErrors.failedUpdateBytesLogFilePath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateBytesLogFilePath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateBytesLogFilePath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateBytesLogFilePath
    target = BytesLogFileTarget()
