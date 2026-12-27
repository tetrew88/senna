"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.failedChangeJsonLogFilePriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeJsonLogFilePriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeJsonLogFilePriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeJsonLogFilePriority
    target = JsonLogFileTarget()
