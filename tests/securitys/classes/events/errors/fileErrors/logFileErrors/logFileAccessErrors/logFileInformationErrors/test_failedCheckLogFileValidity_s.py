"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedCheckLogFileValidity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckLogFileValidity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckLogFileValidity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckLogFileValidity
    target = LogFileTarget()
