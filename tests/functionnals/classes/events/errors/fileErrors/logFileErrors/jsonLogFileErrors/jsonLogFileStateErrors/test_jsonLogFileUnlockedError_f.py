"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.jsonLogFileUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileUnlockedError
    target = JsonLogFileTarget()
