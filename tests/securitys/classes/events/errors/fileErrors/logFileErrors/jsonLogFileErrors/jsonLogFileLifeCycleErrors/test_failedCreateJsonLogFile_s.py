"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileLifeCycleErrors.failedCreateJsonLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateJsonLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateJsonLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateJsonLogFile
    target = JsonLogFileTarget()
