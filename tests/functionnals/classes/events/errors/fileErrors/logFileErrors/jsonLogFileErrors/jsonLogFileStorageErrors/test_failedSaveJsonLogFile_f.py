"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStorageErrors.failedSaveJsonLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveJsonLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveJsonLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveJsonLogFile
    target = JsonLogFileTarget()
