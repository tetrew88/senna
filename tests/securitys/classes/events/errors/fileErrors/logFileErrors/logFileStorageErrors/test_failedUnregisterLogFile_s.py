"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStorageErrors.failedUnregisterLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterLogFile
    target = LogFileTarget()
