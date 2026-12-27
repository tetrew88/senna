"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileOperationEvents.bytesLogFileManipulationEvents.bytesLogFileManipulationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileManipulationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileManipulationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileManipulationEvent
    target = BytesLogFileTarget()
