"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.failedActivateJsonLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateJsonLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateJsonLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateJsonLogFile
    target = JsonLogFileTarget()
