"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileError
    target = JsonLogFileTarget()
