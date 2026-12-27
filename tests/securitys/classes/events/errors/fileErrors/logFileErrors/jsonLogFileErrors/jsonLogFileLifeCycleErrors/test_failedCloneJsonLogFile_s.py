"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileLifeCycleErrors.failedCloneJsonLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneJsonLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneJsonLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneJsonLogFile
    target = JsonLogFileTarget()
