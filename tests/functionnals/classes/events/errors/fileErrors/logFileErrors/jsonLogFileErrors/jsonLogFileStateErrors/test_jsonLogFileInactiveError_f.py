"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.jsonLogFileInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileInactiveError
    target = JsonLogFileTarget()
