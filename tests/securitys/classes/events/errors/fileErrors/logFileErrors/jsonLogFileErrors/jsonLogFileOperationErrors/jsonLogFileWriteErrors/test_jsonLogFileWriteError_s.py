"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileOperationErrors.jsonLogFileWriteErrors.jsonLogFileWriteError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileWriteError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileWriteError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileWriteError
    target = JsonLogFileTarget()
