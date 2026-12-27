"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStorageErrors.failedSaveLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveLogFile
    target = LogFileTarget()
