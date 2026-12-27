"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.failedChangeLogFilePriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeLogFilePriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeLogFilePriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeLogFilePriority
    target = LogFileTarget()
