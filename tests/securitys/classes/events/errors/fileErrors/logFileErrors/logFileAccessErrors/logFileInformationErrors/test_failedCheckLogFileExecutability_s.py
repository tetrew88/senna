"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedCheckLogFileExecutability import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckLogFileExecutability_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckLogFileExecutability

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckLogFileExecutability
    target = LogFileTarget()
