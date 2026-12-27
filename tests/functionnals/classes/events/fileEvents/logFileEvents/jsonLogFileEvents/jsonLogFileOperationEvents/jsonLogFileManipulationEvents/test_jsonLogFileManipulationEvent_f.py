"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileOperationEvents.jsonLogFileManipulationEvents.jsonLogFileManipulationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileManipulationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileManipulationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileManipulationEvent
    target = JsonLogFileTarget()
