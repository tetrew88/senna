"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedCheckJsonLogFileReadability import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckJsonLogFileReadability_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckJsonLogFileReadability

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckJsonLogFileReadability
    target = JsonLogFileTarget()
