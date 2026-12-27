"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedCheckJsonLogFileExecutability import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckJsonLogFileExecutability_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckJsonLogFileExecutability

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckJsonLogFileExecutability
    target = JsonLogFileTarget()
