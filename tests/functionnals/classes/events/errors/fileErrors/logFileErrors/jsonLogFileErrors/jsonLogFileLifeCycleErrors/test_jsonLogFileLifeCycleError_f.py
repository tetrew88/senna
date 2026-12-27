"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileLifeCycleErrors.jsonLogFileLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileLifeCycleError
    target = JsonLogFileTarget()
