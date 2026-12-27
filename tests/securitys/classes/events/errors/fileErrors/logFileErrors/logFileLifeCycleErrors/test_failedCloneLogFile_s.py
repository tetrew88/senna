"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileLifeCycleErrors.failedCloneLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneLogFile
    target = LogFileTarget()
