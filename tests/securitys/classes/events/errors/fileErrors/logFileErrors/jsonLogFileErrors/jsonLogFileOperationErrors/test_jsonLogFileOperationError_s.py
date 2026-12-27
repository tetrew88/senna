"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileOperationErrors.jsonLogFileOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileOperationError
    target = JsonLogFileTarget()
