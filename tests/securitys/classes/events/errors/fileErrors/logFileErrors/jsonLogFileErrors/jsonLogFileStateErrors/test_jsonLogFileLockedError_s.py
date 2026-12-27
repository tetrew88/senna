"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.jsonLogFileLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileLockedError
    target = JsonLogFileTarget()
