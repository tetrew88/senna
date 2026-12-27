"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileOperationEvents.jsonConfigFileManipulationEvents.jsonConfigFileManipulationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileManipulationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileManipulationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileManipulationEvent
    target = JsonConfigFileTarget()
