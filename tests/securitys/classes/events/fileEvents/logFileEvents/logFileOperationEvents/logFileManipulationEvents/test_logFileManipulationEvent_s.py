"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileOperationEvents.logFileManipulationEvents.logFileManipulationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileManipulationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileManipulationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileManipulationEvent
    target = LogFileTarget()
