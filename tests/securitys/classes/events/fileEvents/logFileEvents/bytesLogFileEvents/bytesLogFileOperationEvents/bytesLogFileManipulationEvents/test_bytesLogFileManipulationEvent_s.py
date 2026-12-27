"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileOperationEvents.bytesLogFileManipulationEvents.bytesLogFileManipulationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileManipulationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileManipulationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileManipulationEvent
    target = BytesLogFileTarget()
