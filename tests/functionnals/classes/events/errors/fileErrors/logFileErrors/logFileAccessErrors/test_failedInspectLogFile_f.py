"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.failedInspectLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectLogFile
    target = LogFileTarget()
