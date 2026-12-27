"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.failedInspectJsonLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectJsonLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectJsonLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectJsonLogFile
    target = JsonLogFileTarget()
