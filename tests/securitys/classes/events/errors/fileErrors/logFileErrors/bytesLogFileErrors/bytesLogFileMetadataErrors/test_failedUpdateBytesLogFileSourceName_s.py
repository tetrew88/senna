"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileMetadataErrors.failedUpdateBytesLogFileSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateBytesLogFileSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateBytesLogFileSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateBytesLogFileSourceName
    target = BytesLogFileTarget()
