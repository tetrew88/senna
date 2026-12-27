"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileLifeCycleErrors.failedUpdateJsonLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateJsonLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateJsonLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateJsonLogFile
    target = JsonLogFileTarget()
