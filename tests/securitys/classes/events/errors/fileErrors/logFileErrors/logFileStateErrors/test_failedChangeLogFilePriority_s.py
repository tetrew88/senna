"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.failedChangeLogFilePriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeLogFilePriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeLogFilePriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeLogFilePriority
    target = LogFileTarget()
