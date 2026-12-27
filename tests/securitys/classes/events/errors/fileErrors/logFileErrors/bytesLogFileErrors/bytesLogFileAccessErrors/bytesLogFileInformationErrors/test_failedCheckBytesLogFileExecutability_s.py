"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedCheckBytesLogFileExecutability import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckBytesLogFileExecutability_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckBytesLogFileExecutability

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckBytesLogFileExecutability
    target = BytesLogFileTarget()
