"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedCheckBytesLogFileExistence import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckBytesLogFileExistence_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckBytesLogFileExistence

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckBytesLogFileExistence
    target = BytesLogFileTarget()
