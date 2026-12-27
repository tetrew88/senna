"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileLifeCycleErrors.failedUpdateLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateLogFile
    target = LogFileTarget()
