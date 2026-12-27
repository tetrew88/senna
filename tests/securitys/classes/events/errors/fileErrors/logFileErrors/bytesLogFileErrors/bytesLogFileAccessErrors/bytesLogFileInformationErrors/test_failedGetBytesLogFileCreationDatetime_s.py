"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedGetBytesLogFileCreationDatetime import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetBytesLogFileCreationDatetime_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetBytesLogFileCreationDatetime

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetBytesLogFileCreationDatetime
    target = BytesLogFileTarget()
