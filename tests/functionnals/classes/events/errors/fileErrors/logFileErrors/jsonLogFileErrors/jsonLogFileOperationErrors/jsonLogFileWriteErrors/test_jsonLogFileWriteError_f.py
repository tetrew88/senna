"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileOperationErrors.jsonLogFileWriteErrors.jsonLogFileWriteError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileWriteError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileWriteError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileWriteError
    target = JsonLogFileTarget()
