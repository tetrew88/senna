"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.failedComputeBytesLogFileChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedComputeBytesLogFileChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedComputeBytesLogFileChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedComputeBytesLogFileChecksum
    target = BytesLogFileTarget()
