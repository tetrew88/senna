"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileOperationEvents.bytesFileManipulationEvents.bytesFileManipulationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileManipulationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileManipulationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileManipulationEvent
    target = BytesFileTarget()
