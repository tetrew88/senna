"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.jsonLogFileReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileReadOnlyError
    target = JsonLogFileTarget()
