"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileOperationEvents.logFileManipulationEvents.logFileManipulationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileManipulationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileManipulationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileManipulationEvent
    target = LogFileTarget()
