"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileLifeCycleErrors.jsonLogFileExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileExpiredError
    target = JsonLogFileTarget()
