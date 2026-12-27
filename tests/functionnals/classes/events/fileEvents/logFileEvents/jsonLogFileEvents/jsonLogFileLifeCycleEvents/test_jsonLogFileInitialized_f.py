"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileLifeCycleEvents.jsonLogFileInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileInitialized
    target = JsonLogFileTarget()
