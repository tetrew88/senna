"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.failedChangeLogFileState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeLogFileState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeLogFileState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeLogFileState
    target = LogFileTarget()
