"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileLifeCycleErrors.failedCloneJsonLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneJsonLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneJsonLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneJsonLogFile
    target = JsonLogFileTarget()
