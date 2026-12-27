"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedGetBytesLogFileAccessDatetime import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetBytesLogFileAccessDatetime_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetBytesLogFileAccessDatetime

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetBytesLogFileAccessDatetime
    target = BytesLogFileTarget()
