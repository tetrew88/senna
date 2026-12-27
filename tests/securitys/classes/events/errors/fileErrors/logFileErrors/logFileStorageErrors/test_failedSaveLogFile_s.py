"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStorageErrors.failedSaveLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveLogFile
    target = LogFileTarget()
