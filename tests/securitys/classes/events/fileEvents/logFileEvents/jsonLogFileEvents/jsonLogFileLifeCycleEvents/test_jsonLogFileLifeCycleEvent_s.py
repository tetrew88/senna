"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileLifeCycleEvents.jsonLogFileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileLifeCycleEvent
    target = JsonLogFileTarget()
