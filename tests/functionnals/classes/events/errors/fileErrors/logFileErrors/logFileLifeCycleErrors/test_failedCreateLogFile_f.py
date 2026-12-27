"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileLifeCycleErrors.failedCreateLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateLogFile
    target = LogFileTarget()
