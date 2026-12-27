"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStorageErrors.failedUnregisterLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterLogFile
    target = LogFileTarget()
