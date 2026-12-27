"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileLifeCycleErrors.failedInitializeLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeLogFile
    target = LogFileTarget()
