"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.jsonLogFileActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileActiveError
    target = JsonLogFileTarget()
