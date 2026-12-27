"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileOperationErrors.jsonLogFileOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileOperationError
    target = JsonLogFileTarget()
