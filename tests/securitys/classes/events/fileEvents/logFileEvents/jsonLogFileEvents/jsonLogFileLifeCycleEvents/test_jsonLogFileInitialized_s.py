"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileLifeCycleEvents.jsonLogFileInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileInitialized
    target = JsonLogFileTarget()
