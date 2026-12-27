"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.failedChangeJsonLogFileState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeJsonLogFileState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeJsonLogFileState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeJsonLogFileState
    target = JsonLogFileTarget()
