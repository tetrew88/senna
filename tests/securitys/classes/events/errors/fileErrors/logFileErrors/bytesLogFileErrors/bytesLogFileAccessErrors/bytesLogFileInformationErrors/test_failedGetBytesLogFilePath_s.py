"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedGetBytesLogFilePath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetBytesLogFilePath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetBytesLogFilePath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetBytesLogFilePath
    target = BytesLogFileTarget()
