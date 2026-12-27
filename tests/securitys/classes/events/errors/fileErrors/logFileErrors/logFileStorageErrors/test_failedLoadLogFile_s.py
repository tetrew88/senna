"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStorageErrors.failedLoadLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadLogFile
    target = LogFileTarget()
