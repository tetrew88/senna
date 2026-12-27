"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileError
    target = JsonLogFileTarget()
