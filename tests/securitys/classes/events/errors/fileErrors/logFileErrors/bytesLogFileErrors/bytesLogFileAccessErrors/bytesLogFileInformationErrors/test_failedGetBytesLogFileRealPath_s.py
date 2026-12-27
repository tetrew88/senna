"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedGetBytesLogFileRealPath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetBytesLogFileRealPath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetBytesLogFileRealPath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetBytesLogFileRealPath
    target = BytesLogFileTarget()
