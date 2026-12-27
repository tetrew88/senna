"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.jsonLogFileUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileUnlockedError
    target = JsonLogFileTarget()
