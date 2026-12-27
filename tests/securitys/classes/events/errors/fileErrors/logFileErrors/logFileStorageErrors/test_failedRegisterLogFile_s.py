"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStorageErrors.failedRegisterLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterLogFile
    target = LogFileTarget()
