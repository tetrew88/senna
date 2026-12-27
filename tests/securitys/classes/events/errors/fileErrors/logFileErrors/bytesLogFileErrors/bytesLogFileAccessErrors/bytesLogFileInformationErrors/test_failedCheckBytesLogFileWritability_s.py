"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedCheckBytesLogFileWritability import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckBytesLogFileWritability_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckBytesLogFileWritability

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckBytesLogFileWritability
    target = BytesLogFileTarget()
