"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.failedCheckBytesLogFileChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckBytesLogFileChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckBytesLogFileChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckBytesLogFileChecksum
    target = BytesLogFileTarget()
