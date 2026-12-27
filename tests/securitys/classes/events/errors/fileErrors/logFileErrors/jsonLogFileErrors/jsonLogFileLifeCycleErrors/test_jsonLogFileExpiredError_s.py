"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileLifeCycleErrors.jsonLogFileExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileExpiredError
    target = JsonLogFileTarget()
