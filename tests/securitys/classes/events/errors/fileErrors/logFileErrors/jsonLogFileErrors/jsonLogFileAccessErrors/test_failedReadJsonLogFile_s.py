"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.failedReadJsonLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedReadJsonLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedReadJsonLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedReadJsonLogFile
    target = JsonLogFileTarget()
