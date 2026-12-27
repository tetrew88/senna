"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileLifeCycleErrors.failedUpdateLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateLogFile
    target = LogFileTarget()
