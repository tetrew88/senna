"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStorageErrors.failedRegisterJsonLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterJsonLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterJsonLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterJsonLogFile
    target = JsonLogFileTarget()
