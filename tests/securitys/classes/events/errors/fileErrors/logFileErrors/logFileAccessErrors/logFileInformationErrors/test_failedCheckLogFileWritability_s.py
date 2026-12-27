"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedCheckLogFileWritability import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckLogFileWritability_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckLogFileWritability

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckLogFileWritability
    target = LogFileTarget()
