"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileAccessDenied
    target = JsonLogFileTarget()
