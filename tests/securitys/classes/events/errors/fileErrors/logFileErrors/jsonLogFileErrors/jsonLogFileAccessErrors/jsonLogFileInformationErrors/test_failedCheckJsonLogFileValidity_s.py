"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedCheckJsonLogFileValidity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckJsonLogFileValidity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckJsonLogFileValidity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckJsonLogFileValidity
    target = JsonLogFileTarget()
