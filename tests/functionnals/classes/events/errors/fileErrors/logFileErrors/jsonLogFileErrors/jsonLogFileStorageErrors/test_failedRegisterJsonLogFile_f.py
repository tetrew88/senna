"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStorageErrors.failedRegisterJsonLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterJsonLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterJsonLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterJsonLogFile
    target = JsonLogFileTarget()
