"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStorageErrors.failedLoadLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadLogFile
    target = LogFileTarget()
