"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedGetBytesLogFileName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetBytesLogFileName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetBytesLogFileName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetBytesLogFileName
    target = BytesLogFileTarget()
