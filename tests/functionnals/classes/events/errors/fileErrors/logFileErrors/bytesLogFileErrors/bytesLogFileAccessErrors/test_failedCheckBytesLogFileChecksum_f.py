"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.failedCheckBytesLogFileChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckBytesLogFileChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckBytesLogFileChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckBytesLogFileChecksum
    target = BytesLogFileTarget()
