"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileLifeCycleErrors.failedCreateLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateLogFile
    target = LogFileTarget()
