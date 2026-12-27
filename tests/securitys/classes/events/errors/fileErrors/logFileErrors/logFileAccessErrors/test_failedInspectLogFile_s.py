"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.failedInspectLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectLogFile
    target = LogFileTarget()
