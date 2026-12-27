"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.failedDisableJsonLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableJsonLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableJsonLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableJsonLogFile
    target = JsonLogFileTarget()
