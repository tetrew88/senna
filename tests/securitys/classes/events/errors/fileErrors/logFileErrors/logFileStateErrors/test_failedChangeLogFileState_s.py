"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.failedChangeLogFileState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeLogFileState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeLogFileState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeLogFileState
    target = LogFileTarget()
