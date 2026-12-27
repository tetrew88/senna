"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.jsonLogFileLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileLockedError
    target = JsonLogFileTarget()
