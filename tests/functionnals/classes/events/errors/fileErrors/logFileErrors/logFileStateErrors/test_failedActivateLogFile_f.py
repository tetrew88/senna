"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.failedActivateLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateLogFile
    target = LogFileTarget()
