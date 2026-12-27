"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.jsonLogFilePriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFilePriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFilePriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFilePriorityError
    target = JsonLogFileTarget()
