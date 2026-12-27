"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.failedReadLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedReadLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedReadLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedReadLogFile
    target = LogFileTarget()
