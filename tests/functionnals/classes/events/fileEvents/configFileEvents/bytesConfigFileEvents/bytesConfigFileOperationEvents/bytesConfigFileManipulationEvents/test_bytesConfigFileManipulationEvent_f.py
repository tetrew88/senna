"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileOperationEvents.bytesConfigFileManipulationEvents.bytesConfigFileManipulationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileManipulationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileManipulationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileManipulationEvent
    target = BytesConfigFileTarget()
