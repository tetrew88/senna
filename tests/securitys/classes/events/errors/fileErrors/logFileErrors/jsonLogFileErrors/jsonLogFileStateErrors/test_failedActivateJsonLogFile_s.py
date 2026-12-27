"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.failedActivateJsonLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateJsonLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateJsonLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateJsonLogFile
    target = JsonLogFileTarget()
