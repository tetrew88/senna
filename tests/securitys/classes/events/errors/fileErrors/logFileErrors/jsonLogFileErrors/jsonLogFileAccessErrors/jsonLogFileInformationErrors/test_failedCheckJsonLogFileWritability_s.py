"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedCheckJsonLogFileWritability import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckJsonLogFileWritability_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckJsonLogFileWritability

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckJsonLogFileWritability
    target = JsonLogFileTarget()
