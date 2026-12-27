"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStorageErrors.failedLoadJsonLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadJsonLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadJsonLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadJsonLogFile
    target = JsonLogFileTarget()
