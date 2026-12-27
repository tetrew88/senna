"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.jsonLogFileStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileStateError
    target = JsonLogFileTarget()
