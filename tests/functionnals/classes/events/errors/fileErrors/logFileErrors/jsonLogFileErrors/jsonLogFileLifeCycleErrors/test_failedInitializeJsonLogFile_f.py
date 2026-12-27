"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileLifeCycleErrors.failedInitializeJsonLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeJsonLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeJsonLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeJsonLogFile
    target = JsonLogFileTarget()
