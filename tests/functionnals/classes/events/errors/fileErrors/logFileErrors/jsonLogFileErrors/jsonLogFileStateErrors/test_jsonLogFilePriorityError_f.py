"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.jsonLogFilePriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFilePriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFilePriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFilePriorityError
    target = JsonLogFileTarget()
