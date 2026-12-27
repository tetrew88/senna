"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStorageErrors.failedSaveJsonLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveJsonLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveJsonLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveJsonLogFile
    target = JsonLogFileTarget()
