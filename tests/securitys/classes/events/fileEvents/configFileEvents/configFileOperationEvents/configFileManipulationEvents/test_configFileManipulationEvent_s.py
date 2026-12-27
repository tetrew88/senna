"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileOperationEvents.configFileManipulationEvents.configFileManipulationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileManipulationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileManipulationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileManipulationEvent
    target = ConfigFileTarget()
