"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileAccessError
    target = JsonLogFileTarget()
