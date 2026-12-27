"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileOperationEvents.jsonFileManipulationEvents.jsonFileManipulationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileManipulationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileManipulationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileManipulationEvent
    target = JsonFileTarget()
