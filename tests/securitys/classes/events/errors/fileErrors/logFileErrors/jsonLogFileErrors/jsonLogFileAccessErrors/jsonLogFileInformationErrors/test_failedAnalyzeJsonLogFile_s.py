"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedAnalyzeJsonLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAnalyzeJsonLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAnalyzeJsonLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAnalyzeJsonLogFile
    target = JsonLogFileTarget()
