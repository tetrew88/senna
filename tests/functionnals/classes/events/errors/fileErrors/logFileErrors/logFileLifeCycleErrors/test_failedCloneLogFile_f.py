"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileLifeCycleErrors.failedCloneLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneLogFile
    target = LogFileTarget()
