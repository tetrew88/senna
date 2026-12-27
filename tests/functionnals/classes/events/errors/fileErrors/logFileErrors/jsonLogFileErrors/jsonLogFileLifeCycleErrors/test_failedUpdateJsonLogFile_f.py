"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileLifeCycleErrors.failedUpdateJsonLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateJsonLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateJsonLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateJsonLogFile
    target = JsonLogFileTarget()
