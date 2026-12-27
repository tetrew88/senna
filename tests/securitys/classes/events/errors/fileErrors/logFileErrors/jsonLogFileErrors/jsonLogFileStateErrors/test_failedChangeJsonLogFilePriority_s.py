"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.failedChangeJsonLogFilePriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeJsonLogFilePriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeJsonLogFilePriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeJsonLogFilePriority
    target = JsonLogFileTarget()
