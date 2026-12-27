"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileLifeCycleErrors.failedInitializeLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeLogFile
    target = LogFileTarget()
