"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileLifeCycleErrors.failedInitializeJsonLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeJsonLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeJsonLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeJsonLogFile
    target = JsonLogFileTarget()
