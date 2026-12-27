"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.jsonLogFileInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileInactiveError
    target = JsonLogFileTarget()
