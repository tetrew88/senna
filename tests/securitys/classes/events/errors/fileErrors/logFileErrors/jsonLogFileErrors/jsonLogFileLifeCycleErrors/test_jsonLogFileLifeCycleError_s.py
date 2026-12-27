"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileLifeCycleErrors.jsonLogFileLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileLifeCycleError
    target = JsonLogFileTarget()
