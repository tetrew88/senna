"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.failedDisableLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableLogFile
    target = LogFileTarget()
