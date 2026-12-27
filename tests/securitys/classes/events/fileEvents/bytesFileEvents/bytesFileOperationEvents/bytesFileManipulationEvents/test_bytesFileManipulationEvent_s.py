"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileOperationEvents.bytesFileManipulationEvents.bytesFileManipulationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileManipulationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileManipulationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileManipulationEvent
    target = BytesFileTarget()
