"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileAccessError
    target = JsonLogFileTarget()
