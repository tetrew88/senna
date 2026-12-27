"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.failedChangeJsonLogFileState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeJsonLogFileState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeJsonLogFileState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeJsonLogFileState
    target = JsonLogFileTarget()
