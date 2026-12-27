"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedCheckJsonLogFileExistence import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckJsonLogFileExistence_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckJsonLogFileExistence

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckJsonLogFileExistence
    target = JsonLogFileTarget()
