"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileLifeCycleErrors.failedCreateJsonLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateJsonLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateJsonLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateJsonLogFile
    target = JsonLogFileTarget()
