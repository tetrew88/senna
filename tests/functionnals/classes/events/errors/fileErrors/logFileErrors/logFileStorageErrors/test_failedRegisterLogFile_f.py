"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStorageErrors.failedRegisterLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterLogFile
    target = LogFileTarget()
