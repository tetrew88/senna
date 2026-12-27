"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileTagsErrors.failedUpdateBytesLogFileTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateBytesLogFileTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateBytesLogFileTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateBytesLogFileTags
    target = BytesLogFileTarget()
