"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileOperationEvents.jsonConfigFileManipulationEvents.jsonConfigFileManipulationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileManipulationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileManipulationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileManipulationEvent
    target = JsonConfigFileTarget()
