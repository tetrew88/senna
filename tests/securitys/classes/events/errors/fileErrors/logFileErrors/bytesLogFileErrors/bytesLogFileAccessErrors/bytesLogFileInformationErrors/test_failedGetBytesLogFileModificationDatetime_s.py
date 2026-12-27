"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedGetBytesLogFileModificationDatetime import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetBytesLogFileModificationDatetime_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetBytesLogFileModificationDatetime

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetBytesLogFileModificationDatetime
    target = BytesLogFileTarget()
