"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedCheckBytesLogFileBinary import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckBytesLogFileBinary_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckBytesLogFileBinary

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckBytesLogFileBinary
    target = BytesLogFileTarget()
