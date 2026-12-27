"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileOperationEvents.jsonLogFileManipulationEvents.jsonLogFileManipulationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileManipulationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileManipulationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileManipulationEvent
    target = JsonLogFileTarget()
