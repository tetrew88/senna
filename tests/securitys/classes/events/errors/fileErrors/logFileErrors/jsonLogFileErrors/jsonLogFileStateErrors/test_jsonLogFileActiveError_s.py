"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.jsonLogFileActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileActiveError
    target = JsonLogFileTarget()
