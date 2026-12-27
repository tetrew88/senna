"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.failedDisableJsonLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableJsonLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableJsonLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableJsonLogFile
    target = JsonLogFileTarget()
