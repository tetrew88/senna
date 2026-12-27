"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.failedInspectJsonLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectJsonLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectJsonLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectJsonLogFile
    target = JsonLogFileTarget()
