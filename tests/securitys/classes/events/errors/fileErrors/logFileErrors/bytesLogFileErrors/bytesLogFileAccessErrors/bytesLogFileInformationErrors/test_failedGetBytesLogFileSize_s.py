"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedGetBytesLogFileSize import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetBytesLogFileSize_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetBytesLogFileSize

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetBytesLogFileSize
    target = BytesLogFileTarget()
