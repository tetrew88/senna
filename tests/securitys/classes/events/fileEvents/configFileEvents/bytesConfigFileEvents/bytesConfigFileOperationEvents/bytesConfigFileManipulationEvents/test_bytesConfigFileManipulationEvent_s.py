"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileOperationEvents.bytesConfigFileManipulationEvents.bytesConfigFileManipulationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileManipulationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileManipulationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileManipulationEvent
    target = BytesConfigFileTarget()
